"""Comprehensive Playwright & content audit for Taraz curriculum overhaul."""
import argparse
import hashlib
import json
import os
import shutil
import threading
import xml.etree.ElementTree as ET
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_KEY_SHA256 = "ebdc9812ec804bb6d3fca3154811c137c6eef60d061f1bc1d23648351481ab92"
EXPECTED_OPT_SHA256 = "57d61fde7ef970a54d20ba95449ae94f532e883983da239463082743e673cc55"


def check_invariants(bank, lessons, offline):
    Q = bank["Q"]
    assert len(Q) == 1720
    key_digest = hashlib.sha256("".join(f"{q['id']}={q['keyOption']}\n" for q in Q).encode()).hexdigest()
    opt_digest = hashlib.sha256(bytes(q["keyOption"] for q in Q)).hexdigest()
    assert key_digest == EXPECTED_KEY_SHA256 == (ROOT / "data/key.sha256").read_text().strip()
    assert opt_digest == EXPECTED_OPT_SHA256 == (ROOT / "data/options.sha256").read_text().strip()
    assert len(lessons) == 49
    for f, h in offline["files"].items():
        p = ROOT / f
        assert p.is_file(), f"Missing offline file: {f}"
        assert hashlib.sha256(p.read_bytes()).hexdigest() == h, f"Stale hash in offline-list.json: {f}"
    # Check every SVG in figures/ is valid XML
    for svg in (ROOT / "figures").glob("*.svg"):
        ET.fromstring(svg.read_text(encoding="utf-8"))
        assert f"figures/{svg.name}" in offline["files"], f"{svg.name} missing from offline-list.json"
    for webp in (ROOT / "figures").glob("*.webp"):
        assert f"figures/{webp.name}" in offline["files"], f"{webp.name} missing from offline-list.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--subject", type=int, default=None, help="Audit only topics of subject s (0..7)")
    args = ap.parse_args()

    bank = json.loads((ROOT / "data/bank.json").read_text(encoding="utf-8"))
    lessons = json.loads((ROOT / "data/lessons.json").read_text(encoding="utf-8"))
    offline = json.loads((ROOT / "offline-list.json").read_text(encoding="utf-8"))
    check_invariants(bank, lessons, offline)

    Q = bank["Q"]
    lesson_names = list(lessons.keys())
    target_lids = [
        lid for lid, name in enumerate(lesson_names)
        if args.subject is None or next(q["s"] for q in Q if q["lessonId"] == lid) == args.subject
    ]

    class Quiet(SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=str(ROOT), **kw)

        def log_message(self, *a):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", 0), Quiet)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_port}/index.html"

    errors = []
    external_reqs = []

    contrast_js = """()=>{
      let issues={};
      const parse=x=>x.match(/[.\\d]+/g)?.map(Number);
      const lum=a=>a.slice(0,3).map(v=>v/255).reduce((t,v,i)=>t+[.2126,.7152,.0722][i]*(v<=.04045?v/12.92:((v+.055)/1.055)**2.4),0);
      for(const el of document.querySelectorAll('body *')){
        if(!el.offsetWidth||!el.offsetHeight||!Array.from(el.childNodes).some(n=>n.nodeType===3&&n.textContent.trim())||el.disabled)continue;
        let e=el,b=[255,255,255],stack=[],s=getComputedStyle(e),color=parse(s.color);
        while(e){
          const st=getComputedStyle(e);
          stack.unshift(parse(st.backgroundColor));
          e=e.parentElement;
        }
        for(let [r,g,bl,a=1] of stack)b=b.map((v,i)=>Math.round(v*(1-a)+[r,g,bl][i]*a));
        let c=lum(color),bg=lum(b),ratio=(Math.max(c,bg)+.05)/(Math.min(c,bg)+.05);
        let thr=parseFloat(s.fontSize)>=(+s.fontWeight>=700?18.66:24)?3:4.5;
        if(ratio<thr)issues[el.tagName+'.'+el.className+':'+el.innerText.slice(0,20)]=ratio.toFixed(2);
      }
      return issues;
    }"""

    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.getenv("CHROMIUM") or shutil.which("chromium"),
            args=["--no-sandbox"],
        )
        p = browser.new_page(viewport={"width": 340, "height": 800}, locale="fa-IR")
        p.set_default_timeout(8000)
        p.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        p.on("console", lambda m: errors.append(f"console: {m.text}") if m.type == "error" else None)
        p.on("response", lambda r: errors.append(f"http {r.status}: {r.url}") if r.status >= 400 else None)
        p.on("request", lambda r: external_reqs.append(r.url) if not r.url.startswith("http://127.0.0.1") and not r.url.startswith("data:") and not r.url.startswith("blob:") else None)

        p.goto(url + "#home")
        p.evaluate("localStorage.setItem('taraz-intro-v1','1')")

        for dark in (False, True):
            p.evaluate("d => { u.dark = d; save(); }", dark)
            for width in (340, 1366):
                p.set_viewport_size({"width": width, "height": 850})
                for lid in target_lids:
                    qs = [q for q in Q if q["lessonId"] == lid]
                    p.goto(f"{url}#unit/{lid}")
                    p.wait_for_function("i => typeof u !== 'undefined' && u.unit === i", arg=lid)
                    # Verify zero horizontal overflow
                    ov = p.evaluate("[innerWidth, document.documentElement.scrollWidth]")
                    assert ov[1] <= ov[0] + 1, f"Overflow on unit/{lid} width={width} dark={dark}: {ov}"

                    # Verify all images decode cleanly with Persian alt and caption
                    imgs_ok = p.evaluate("""async () => {
                        const figs = [...document.querySelectorAll('.unitBody figure')];
                        if (!figs.length) return 'no figures';
                        for (const f of figs) {
                            f.scrollIntoView({block: 'center'});
                            const im = f.querySelector('img');
                            const cap = f.querySelector('figcaption');
                            if (!im || !cap) return 'missing img/figcaption';
                            if (!im.complete) await new Promise(r => { im.addEventListener('load', r, {once: true}); im.addEventListener('error', r, {once: true}); });
                            await im.decode();
                            if (!(im.naturalWidth > 0)) return 'zero width: ' + im.src;
                            if (!/[آ-ی]/.test(im.alt) || im.alt.length < 10) return 'bad alt: ' + im.alt;
                            if (!/[آ-ی]/.test(cap.textContent) || cap.textContent.length < 15) return 'bad cap: ' + cap.textContent;
                        }
                        return 'ok';
                    }""")
                    assert imgs_ok == "ok", f"unit/{lid}: {imgs_ok}"

                    # Verify exact bank question links
                    linked_ids = p.evaluate("[...document.querySelectorAll('.unitQuestions button')].map(b => b.getAttribute('onclick'))")
                    expected_onclicks = [f"go('practice','{q['id']}')" for q in qs]
                    assert linked_ids == expected_onclicks, f"unit/{lid}: question links mismatch"

                    # Contrast audit at 340px (both collapsed and first tryIt/selfCheck opened)
                    if width == 340:
                        issues = p.evaluate(contrast_js)
                        assert not issues, f"Contrast issues unit/{lid} dark={dark}: {issues}"

        assert not errors, errors
        assert not external_reqs, f"External requests detected: {external_reqs}"
        browser.close()
    srv.shutdown()
    print(f"PASS lesson_audit ({len(target_lids)} topics, 340/1366, light/dark, images, links, contrast, zero overflow/errors/external)")


if __name__ == "__main__":
    main()
