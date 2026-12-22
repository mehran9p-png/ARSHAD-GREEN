'use strict';
const assert=require('node:assert/strict');
require('../math.js');
const {formula,inline}=TarazMath;
function expect(s,tags){
 const html=formula(s);
 const counts=Object.fromEntries(Object.keys(tags).map(t=>[t,(html.match(new RegExp('<'+t+'[ >]','g'))||[]).length]));
 assert.deepEqual(counts,tags,s);
 assert.doesNotMatch(html.replace(/<[^>]+>/g,''),/[_^/]/,s);
 return html;
}
let a=expect('NPV_CE = Σ [α_t E(CF_t) / (1 + r_f)^t] − I_0',{mfrac:1,msub:5,msup:1});
assert.match(a,/∑/);
a=expect('MIRR = (FV_inflows(k) / PV_outflows(k))^(1/n) − 1',{mfrac:2,msub:2,msup:1});
assert.match(a,/<msup>.*<mfrac>.*inflows.*outflows.*<mfrac>.*1.*n/);
expect('ΔOCF = (ΔRev − ΔCost)(1 − T) + ΔDep × T',{mo:9});
expect('Σ_{k=0}^n C(n,k)',{munderover:1});
expect('∫₀^{π²} sin(√x) dx',{msubsup:1,msqrt:1,msup:1});
expect('lim_{h→0} [f(a+h)−f(a)]/h',{munder:1,mfrac:1});
expect('A = [[2, −1], [−3, 2]]',{mtable:1,mtr:2,mtd:4});
expect('XA = [1, 0]',{mtable:0,mn:2});
expect('σ_{e,i}²',{msubsup:1});
expect('P(Hᵢ|D) = P(Hᵢ)P(D|Hᵢ)/Σⱼ P(Hⱼ)P(D|Hⱼ)',{mfrac:1,munder:1});
expect('√(1+x²) + ∛(x−5)',{msqrt:1,mroot:1,msup:1});
assert.ok(!inline('در `1403-207` و `if only` و `a ___ receipt`').includes('<math'));
assert.ok(inline('اینجا `x_1` است').includes('<msub>'));
assert.ok(!inline('~x^2 <img src=x onerror=alert(1)>~',true).includes('<img'));
console.log('PASS example notation, bounds, nested exponents, matrices, vectors, conditional probability, safe mixed Persian and English');

// Assert operands, not only the number of MathML constructs.
const fraction=(a,b)=>'<mfrac><mrow><mn>'+a+'</mn></mrow><mrow><mn>'+b+'</mn></mrow></mfrac>';
assert.ok(formula('100,000,000 / 40,000 = 2500').includes(fraction('100,000,000','40,000')));
assert.match(formula('√200,000'),/<msqrt>(?:<mrow>)?<mn>200,000<\/mn>(?:<\/mrow>)?<\/msqrt>/);
const call=formula('P_call = 30,000 / (500 × 0.75) = 30,000 / 375 = 80');
assert.ok(call.includes(fraction('30,000','375')));
assert.match(call,/<mfrac><mrow><mn>30,000<\/mn><\/mrow><mrow>.*?<mn>500<\/mn><mo>×<\/mo><mn>0.75<\/mn>/);
assert.match(formula('حد چپ = حد راست'),/<mtext dir="rtl">حد چپ<\/mtext>.*<mtext dir="rtl">حد راست<\/mtext>/);
assert.ok(!inline('1403/12/01').includes('mfrac'));
console.log('PASS grouped numerals, numerator, denominator, radical scope and RTL terms');
