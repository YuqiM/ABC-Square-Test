from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
import os
from pathlib import Path
d=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
for k,f in [('t','fraunces/Fraunces_400Regular.ttf'),('b','dm-sans/DMSans_700Bold.ttf'),('r','inter/Inter_400Regular.ttf'),('m','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]:
 pm.registerFont(TTFont(k,str(d/f)))
nav='#101a33';teal='#046659';muted='#485a72';line='#c7d5dd';rust='#ae3e28';cream='#faf9f3'
c=Canvas('Essay.pdf',pagesize=(612,792),invariant=1)
c.setTitle('The square test | An elementary reduction of abc')
c.setAuthor('Yuqi Meng project • AI-assisted')
def txt(x,y,s,n=12,k='r',ink=nav,mid=False):
 w=pm.stringWidth(s,k,n)
 if mid:x-=w/2
 assert x>=20 and x+w<593,(s,x,w)
 assert all(ord(i) in pm.getFont(k).face.charWidths for i in s),[(i,k) for i in s if ord(i) not in pm.getFont(k).face.charWidths]
 c.setFillColor(HexColor(ink));c.setFont(k,n);c.drawString(x,792-y,s)
def rect(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,792-y-h,w,h,fill=1,stroke=0)
def page(num,topic,title):
 global y
 rect(0,0,612,792,cream)
 txt(48,44,'A B C    /    '+topic.upper(),10,'b',teal)
 txt(500,44,f'{num:02d}   /   10',10,'b',teal)
 rect(48,58,516,1,line);txt(47,106,title,31,'t')
 y=143
def para(s,n=11.9):
 global y
 for z in simpleSplit(s,'r',n,514):
  txt(48,y,z,n);y+=n*1.42
 y+=9
def sub(s):
 global y
 y+=4;txt(48,y,s,16,'b',teal);y+=26
def eq(s,n=17,col=rust):
 global y
 y+=8;txt(306,y,s,n,'m',col,True);y+=37
def end(tag):
 global y
 print(y);assert y<714
 rect(48,717,516,1,line)
 txt(48,739,tag,9.2,'m',teal)
 txt(48,762,'YUQI MENG     /     JSP-000010     /     EXPOSITION v1.0.0     /     AI-ASSISTED',8.6,'b',muted)
 c.showPage()
def tiles(x,y,l,b):
 h=l-b
 for dx,dy,w,z,color in [(0,0,h,b,'#77e3c6'),(h,0,b,h,'#47b8ac'),(b,h,h,b,'#75bbdb'),(0,b,b,h,'#a2b5ea'),(b,b,h-b,h-b,'#ffcf76')]:
  rect(x+dx+.8,y+dy+.8,w-1.6,z-1.6,color)
  if min(w,z)>25:txt(x+dx+w/2,y+dy+z/2+4,'a²' if dx==dy==b else 'bc',14,'m',nav,True)
def table(xs,data):
 global y
 for j,row in enumerate(data):
  rect(48,y-16,516,.6,line)
  for x,t in zip(xs,row):txt(x,y,t,11.5,'m',teal if not j else nav)
  y+=27
 y+=8
page(1,'The question','The square test')
txt(48,142,'Can two odd squares carry the whole abc conjecture?',17,'t',teal)
tiles(50,182,224,61)
txt(308,214,'Four equal rectangles',15,'b')
txt(308,240,'Each has area bc.',12.5)
txt(308,286,'One central square',15,'b')
txt(308,312,'The hole has side c − b.',12,'m')
txt(308,358,'One outer square',15,'b')
txt(308,384,'The whole has side c + b.',12,'m')
y=449
para('Suppose someone promises to settle abc, but only for sums whose first term and total are odd squares. Would that be enough? The picture suggests a way to put an arbitrary sum into the promised form. The danger is that changing a sum changes its prime divisors.')
para('Here is the surprise. Every exception can be carried across if we lower the exponent by a precise amount. Keep the old exponent and an exception can disappear. A near miss will let us watch that happen.')
sub('How to use this guide')
para('Pages 2–6 prove the reduction. Pages 7–8 explain where the hard part lives in the published work. The companion film gives a first pass in under three minutes. Open Lab.html to change the numbers.',12)
end('A reduction of one statement to another. No claim of a new proof of abc.')
page(2,'A measurement','A hit is allowed')
para('Write a + b = c with positive integers and no prime common to a and b. Then no prime divides any two terms. Write R for the radical of abc, the product of its distinct prime divisors. Multiplicity disappears.')
eq('1 + 80 = 81          80 = 2⁴ × 5          81 = 3⁴')
eq('R = 2 × 3 × 5 = 30',20,teal)
para('Fix a margin ε greater than zero. Call a triple a hit when c exceeds R raised to 1 + ε. The classical finiteness statement allows hits, but says there are only finitely many at each fixed margin. The order of those words matters. The finite set is allowed to depend on the margin.')
sub('Can you decide a hit without logarithms?')
para('Choose a margin of one fifth. Raising both sides to the fifth power preserves the strict comparison. The larger number below is on the left.')
eq('81⁵ = 3,486,784,401     >     729,000,000 = 30⁶',15)
para('For a rational margin p/q with p and q positive, the lab compares two integers. It never rounds a logarithm to decide a boundary case.')
eq('c > R^(1 + p/q)     ⇔     c^q > R^(q + p)',15)
para('This first example already starts and ends with odd squares. We use it because transforming it again reveals how narrowly the old test can fail. For a starting triple outside that family, try 63 + 1 = 64 on page 6.')
end('Lab.html • Near miss       Lean • rad, Hit, dial and worked')
page(3,'The transformation','Build the same square two ways')
para('At least one input is odd because the inputs are coprime. Swap them if necessary and call an odd one a. Then b and c have opposite parity, so x = b + c is odd. For the diagram take 5 + 3 = 8, giving x = 11.')
tiles(49,220,212,212*3/11)
txt(299,257,'Trace the outside',14,'b',teal)
txt(299,285,'11² = 121',19,'m')
txt(299,338,'Add the five pieces',14,'b',teal)
txt(299,367,'5² + 4 × 3 × 8 = 121',16,'m')
txt(299,409,'The central side is 8 − 3 = 5.',11,'m',muted)
y=472
eq('a² + 4bc = (b + c)² = x²',20)
para('Each input of the new sum is positive. A prime dividing a² would divide a. It could divide neither b nor c, nor could it be two. So the two new inputs are coprime. The first number and the total are now odd squares.')
sub('Undo the construction')
para('Given a coprime sum u² + w = v² with positive odd u and v, recover a = u, b = (v − u)/2 and c = (v + u)/2. They are positive integers. Since 4bc equals w, any prime common to u and b would divide u² and w. These operations recover the ordered parent with a odd.',12)
end('Lean • formula, prim, recover, reverse_formula and inverse')
page(4,'The prime factors','Exactly what did we pay?')
para('Squaring a number leaves its prime divisors unchanged. The four rectangles bring in a factor of four, but two already divides bc. That leaves only the primes in x to inspect.')
sub('Why each prime in x is new')
para('If a prime divided x and b, it would divide c = x − b. That contradicts coprimality. The same argument works with b and c reversed. If the prime divided x and a, it would divide x − a = 2b. The side x is odd, so the prime would have to divide b. We already ruled that out.')
eq('R′ = R · rad(x) ≤ R · x',20)
para('The equality describes what actually happens. The inequality is the most we need to budget for the transformation. Here are three inputs with different costs.')
table([50,204,262,326,414,485],[['Input','R','x','rad(x)','R′','x / rad(x)'],['1 + 80 = 81','30','161','161','4,830','1'],['7 + 9 = 16','42','25','5','210','5'],['169 + 343 = 512','182','855','285','51,870','3']])
para('For 855 = 3² × 5 × 19 the second copy of three is free. In contrast, 161 = 7 × 23 costs the full factor. That makes the first row a good stress test.')
sub('Where parity matters')
para('Starting with a even would let two divide both a² and 4bc. For 80 + 1 = 81, the uncorrected construction gives 6,400 + 324 = 6,724, a sum with a common factor of four.',12)
end('Lean • no_overlap, support, rad_le and exact_cost')
page(5,'The turning point','The old threshold misses')
para('Apply the construction to 1 + 80 = 81. The outer side is 161. The new equation and the new radical are')
eq('1 + 25,920 = 25,921          R′ = 4,830',17)
para('Keep the margin at one fifth. The predicted threshold is about 26,347.33. The square misses it by about 1.62 percent. The exact test gives a strict miss.')
eq('25,921⁵ < 4,830⁶',20)
sub('Find a margin that works every time')
para('We know R^(1 + ε) < c < x for any original hit. We need (Rx)^(1 + δ) < x² to cover even the most expensive possible side. Divide the desired inequality by x^(1 + δ). It now asks for R^(1 + δ) < x^(1 − δ).')
para('Raise the known inequality to 1 − δ. To get exactly the right exponent on R, solve the following equation.')
eq('(1 + ε)(1 − δ) = 1 + δ        ⇒        δ = ε / (2 + ε)',15)
para('This δ lies strictly between zero and one. The power preserves the inequality. Multiplying back proves the new sum is a hit. We have found a sufficient margin without trying to optimize it.')
eq('1/5  →  1/11           4,830¹² < 25,921¹¹',17,teal)
para('The lab displays the full integers. The formal example checks the real inequalities as well as the integer tests.')
end('Lean • margin, transfer, worked, dial and fails_same_margin')
page(6,'The quantifiers','A finite box is enough')
para('Let ordinary abc mean finiteness of all hits for every positive margin. Let square abc ask the same question only when the first input and the total are odd squares. The ordinary statement implies the square statement by taking a subset.')
sub('The less obvious direction')
para('Assume square abc. Fix any ε greater than zero. Set δ = ε/(2 + ε) once, before inspecting any triples. Every ordinary hit at ε gives a square hit at this same δ. All those square hits lie in a finite set by assumption.')
para('Let N be an upper bound on the totals of that finite set, taking zero for the empty set. Every original hit satisfies')
eq('a, b ≤ c < b + c ≤ (b + c)² ≤ N',18)
para('Thus all three original coordinates are bounded integers. There are only finitely many choices. Even if the reordering of inputs loses information, this argument works. It needs no injectivity.')
sub('A second experiment')
para('Use 63 + 1 = 64. Its radical is 42. With ε = 1/10 it is a hit. The transformed sum is 3,969 + 256 = 4,225 with radical 2,730. Its old-margin test fails, while the one at δ = 1/21 succeeds. That total is an odd square even though 64 was even.')
eq('ordinary abc   ⇔   odd-square abc',19,teal)
para('We have changed the problem. We have not supplied the bound N. A finite computer search cannot fill that gap.',12)
end('Lean • equivalence       Lab.html • Outside the family')
page(7,'The external proof   /   1','Why look for a spaced list?')
para('The square test above is independent of the OpenAI proof. To see one way the published formalization addresses finiteness itself, start with its classical argument over the rationals. Fix a margin and take logs. Let H = log c and L = log R. A hit has a fixed proportional shortfall in L.')
eq('L < (1 − η)H             η = ε / (1 + ε)',17)
para('If hits at this margin were infinite, their heights would be unbounded. A ceiling on H would bound c, hence every coordinate. So pick a first hit above any prescribed positive starting height. After each choice pick a hit higher than any prescribed finite multiple of the last height.')
sub('A small numerical rehearsal')
table([52,186,326,449],[['Chosen height','10','45','200'],['Required next','≥ 40','≥ 180','≥ 800']])
para('This is an illustration with factor four. The entries are hypothetical log heights. The argument does not claim the existence of triples with these values. Notice that unboundedness would let us request any fixed finite length, even if the real parameters are enormous.')
para('The classical Lean development defines a forbidden list with an explicit spacing rule and starting threshold once auxiliary parameters are fixed. Ruling out just one sufficiently long such list for each defect is enough. Its deduction uses an existence argument for the bound. A separate effective result addresses computation.')
sub('What to read in the source')
para('Start in Rational/Deduction.lean at exceptional_bound. Compare Bad in Rational/Base.lean and Forbidden in Rational/ListBound.lean. Their height and logarithmic radical are called H and R. Our R denotes the radical itself.',11.7)
end('External source • OpenAI family 383, classical proof at d8a83e95f278 [3–5]')
page(8,'The external proof   /   2','Why does a saving matter?')
para('For a nonzero rational number, the usual absolute value and the prime absolute values multiply to one. Take 12. Its magnitudes at infinity, two and three are 12, 1/4 and 1/3. Every other prime contributes one. Choosing the cheaper of 12 and 1 at each place changes the product.')
eq('min(12,1) · min(1/4,1) · min(1/3,1) = 1/12',15)
para('There is no contradiction. Different columns supplied the minima. A number that is cheap everywhere at once would be a very different object.')
sub('How the formal argument connects the choices')
para('In the external development, probes are matrices with alternatives. At each place an alternative may be selected to make all its entries small. A negative average bound on the logarithmic sizes expresses a saving. Additional polynomial certificates impose compatibility. At each label, multiplying by the certificate makes alternatives agree through prescribed orders. At the target the product must also agree with the identity to the required order.')
para('The construction turns these conditions into transport data with decoding requirements. The cost argument shows that a suitably separated label with a saving forces a jump in a measure of cost. The classical list supplies many such labels. A separate bound forces a small increment somewhere, contradicting the required jump.')
sub('Which part is hard?')
para('The scalar example illustrates the danger of switching alternatives. It cannot establish compatibility, supply the certificates or prove the price estimates. These are substantive results in the external argument. Our square test bypasses none of them.')
end('Source guide • Probes, Certificate, Assembly/Reduction and Cost/FinalAssembly [4]')
page(9,'The external proof   /   3','Can one row do both jobs?')
para('Try a miniature version of the compatibility condition. Take a polynomial row G = (A, B) over the rationals. Its two alternatives at each label are columns. Read the two outputs by taking dot products.')
table([52,158,369],[['Label','Columns','Outputs'],['0','(1,0) and (1,1)','A and A + B'],['1','(0,1) and (1,1)','B and A + B']])
para('Agreement through first order at a label means that the difference has zero value and zero derivative there. At label zero the outputs must also reproduce the constant one through first order. What must the row remember?')
eq('X² divides B and A − 1.      (X − 1)² divides A.',15)
sub('A price in degree')
para('A quadratic or lower would have to be a constant multiple of the square of X minus one, meaning (X − 1)². Its value at zero forces that multiple to be one, but then its slope there is minus two. A cubic can do the job.')
eq('A = (1 − X)²(1 + 2X) = 1 − 3X² + 2X³,    B = X²',15)
para('Check label one. Both outputs have value one and slope two. That slope is allowed because only label zero is the target. Requiring identity at every label would change the problem.')
sub('Where the analogy ends')
para('This is an ordinary polynomial exercise inspired by HasCert [4]. The external proof works with weighted variables, reductions and a prescribed jet radius. Here we imposed no arithmetic saving. The exercise isolates how reconciling local choices can consume a degree budget.',11.6)
end('Try a modification • With values alone, A = 1 − X and B = X suffice.')
page(10,'Evidence and attribution','What can a reader check?')
para('Run the checks in README.md. The two Lean files use Mathlib alone. They verify the elementary transformation, its inverse, threshold transfer, the worked comparison and the equivalence. Neither imports the external proof. The lab uses integer powers for the decisions. The film uses rounded decimals for explanation.',12)
para('The prize asks about finiteness. MathDB also states the version with a constant. Finitely many exceptions can be absorbed into a constant by taking two plus an upper bound for the exceptional totals, since R is at least one. Conversely, apply the constant bound at ε/2 to a hit at ε. Then R^(ε/2) is bounded by that constant, bounding R and hence c. Bridge.lean checks both directions. Its cutoff adapts the argument in [4].',12)
sub('Primary sources and prior work')
base='https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC'
refs=[('1   MathDB #316096, statements and public discussion','https://mathdb.com/p/e0b2f3ac060f/abc-conjecture'),('2   J. P. van der Horst, Finding ABC-triples using Elliptic Curves (2010), transfer method','https://www.universiteitleiden.nl/binaries/content/assets/science/mi/scripties/vanderhorstmaster.pdf#page=19'),('3   OpenAI, The abc conjecture, December 11 edition and bibliographic details','https://github.com/openai/math/tree/main/preprints/The-abc-conjecture-December-11-2026'),('4   OpenAI classical Lean source, pinned revision d8a83e95f278',base),('5   Andrew V. Sutherland, independent checks of family 383','https://math.mit.edu/~drew/abc/'),('6   Justin Sun Prize catalog, JSP-000010','https://github.com/TheJustinSunPrize/awards/blob/main/problems/catalog-0001-0100.md#JSP-000010')]
for label,url in refs:
 txt(48,y,label,11,'r',teal);c.linkURL(url,(48,792-y-3,564,792-y+12),relative=0);y+=23
y+=10
sub('Credit and limits')
para('Yuqi Meng initiated the project. ChatGPT developed this edition, including the exposition, proofs, software, artwork and synthetic narration. The quadratic transformation has prior literature [2]. No priority for the reduction or solution of abc is claimed. The independent checks [5] concern the external Lean files. They do not certify this exposition or constitute a prize decision.',11.8)
end('Exposition v1.0.0   /   Source references are clickable.')
c.save()
