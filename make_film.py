"""Render from this directory with Pillow and ffmpeg. Pass a text file listing
three 56 s narration WAVs, one per line. Omit it for a silent captioned cut."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import subprocess as sp,sys,os,math
rows=Path('narration.txt').read_text().splitlines()
assert len(rows)==24
path=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
@lru_cache(None)
def face(k,n):
    return ImageFont.truetype(str({'b':path/'dm-sans/DMSans_700Bold.ttf','t':path/'fraunces/Fraunces_400Regular.ttf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','r':path/'dm-sans/DMSans_400Regular.ttf'}[k]),n)
bg='#101a33';ice='#e9f3ff'; mint='#77e3c6'; gold='#ffd271'; coral='#ff9584'; mist='#aac0dc'; rail='#344468'
def txt(x,y,s,n=32,c=ice,k='m',a='mm'):
    f=face(k,n);box=D.textbbox((x,y),s,font=f,anchor=a)
    assert min(box[0],box[1])>=0 and box[2]<1280 and box[3]<720,(s,box)
    D.text((x,y),s,font=f,anchor=a,fill=c)
def line(x,y,u,v,col=rail,w=2):D.line((x,y,u,v),fill=col,width=w)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
def diagram(x,y,l,k,parts,offset=0):
    b=l*k;c=l-b
    for i,(u,v,w,h,dx,dy) in enumerate([(0,0,c,b,0,-1),(c,0,b,c,1,0),(b,c,c,b,0,1),(0,b,b,c,-1,0)]):
        if i>=parts:continue
        X=x+u+offset*dx;Y=y+v+offset*dy
        D.rectangle((X,Y,X+w,Y+h),fill=[mint,'#41b5ae','#75bbdb','#9aabef'][i],outline=bg,width=3)
        if w>45 and h>45:txt(X+w/2,Y+h/2,'bc',27,bg,'b')
    if parts==4:
        D.rectangle((x+b,y+b,x+c,y+c),fill=gold,outline=bg,width=2)
        if c-b>58:txt(x+l/2,y+l/2,'a²',35,bg,'m')
def mark(x,y,num,col):
    D.ellipse((x-38,y-38,x+38,y+38),fill=col)
    txt(x,y,str(num),32,bg,'b')
def frame(t):
    global D
    im=Image.new('RGB',(1280,720),bg);D=ImageDraw.Draw(im)
    i=int(t//7);s=t%7;v=smooth(s/3.6)
    if i>=24:
        txt(640,154,'The square test',73,ice,'t')
        txt(640,256,'Yuqi Meng   /   abc exposition   /   v1.0.0',31,mint,'b')
        txt(640,363,'Quadratic transformation in J. P. van der Horst (2010), p. 19',26)
        txt(640,414,'AI-assisted mathematics, writing, visuals and synthetic narration',25,mist)
        txt(640,508,'ABCSquares.lean     •     Lab.html     •     Essay.pdf',27,gold)
        return im
    title=['The square test','Keep just the odd squares','A small sum with large powers','Which primes survive?','Count each prime once','An exact test','One exception is allowed','Turn a sum into a square','Start on the odd side','One rectangle','Leave a square in the middle','Read the outer edge','The price in primes','Two was already there','The new primes are separate','A worst-case estimate','Back to the original sum','Raise the bar','A near miss','Change the margin','Why this always works','A ceiling for the original sums','Two equivalent statements','Your turn'][i]
    txt(62,48,'A B C     /     '+['THE PUZZLE','THE GEOMETRY','THE MARGIN'][i//8],21,mint,'b','lm')
    txt(1218,48,'%02d    /    24'%(i+1),21,mist,'b','rm')
    line(62,82,1218,82)
    txt(61,143,title,54,ice,'t','lm')
    if i<2:
        for k in range(1,65):
            x=82+61*((k-1)%10);y=220+51*((k-1)//10)
            good=k in (1,9,25,49)
            if good or i==0 and k>64*v:
                D.rectangle((x-20,y-20,x+20,y+20),fill=gold if good else rail)
                txt(x,y,str(k),18,bg if good else mist,'b')
        txt(947,287,'a + b = c',45)
        txt(947,380,'a = u²     c = v²',37,gold)
        txt(947,473,'u and v odd',28,mint,'b')
    elif i<=6:
        if i<5:
            for j,(a,b) in enumerate([('1','no primes'),('80','2⁴ × 5'),('81','3⁴')]):
                x=260+380*j;txt(x,265,a,75,ice,'t')
                if j<2:txt(x+190,265,['+','='][j],53,mist)
                if i>2 or v>.7:txt(x,370,b,34,mint)
            line(145,440,1135,440)
            if i==4:txt(640,510,'R = 2 × 3 × 5 = 30',42,gold)
            else:
                for j,p in enumerate([2,3,5]):mark(520+j*120,513,p,gold if i==3 or v>.7 else mist)
        elif i==5:
            for k,(s0,z,n,col) in enumerate([('81⁵',3486784401,803,mint),('30⁶',729000000,168,gold)]):
                y=269+k*105;txt(150,y,s0,35);line(241,y,242+v*n,y,col,42)
                txt(242+v*n,y-45,f'{z:,}',23,col,'b','lm' if k else 'rm')
            txt(640,504,'81 > 30^(1 + 1/5)',40,mint)
        else:
            txt(640,266,'Fix ε > 0',42,mint)
            txt(640,373,'c > R^(1 + ε)',60,gold)
            txt(640,494,'Only finitely many coprime exceptions?',37,ice,'t')
    elif i<=15:
        if i==7:diagram(161,240,292,.27,4,50)
        elif i==8:diagram(161,240,292,.27,4,47)
        elif i==9:diagram(161,240,292,.27,1)
        else:diagram(149,213,346,.27,4,42*(1-v) if i==10 else 0)
        a,b,c=[('a + b = c','Four copies of bc','Drawing uses a wider central gap.'),('gcd(a, b) = 1','choose a odd','Swap the inputs if necessary.'),('a = c − b','area = bc','Long side c, short side b.'),('a² + 4bc','a = c − b','Four equal areas and a hole.'),('x = b + c','a² + 4bc = x²','x = a + 2b is odd.'),('R = rad(abc)','R′ = rad(a² · 4bc · x²)','What new factors can appear?'),('b and c differ in parity','2 divides bc','The factor 4 costs no new prime.'),('gcd(x, bc) = 1','gcd(x, a) = 1','x = a + 2b and a is odd.'),('R′ = R · rad(x)','R′ ≤ R · x','Each distinct factor counts once.')][i-7]
        if i==9:txt(305,444,'b × c',48,mint)
        txt(873,269,a,36);txt(873,370,b,39,gold);txt(873,483,c,26,mint,'b')
    elif i<19:
        if i<18:
            txt(640,238,'1  +  80  =  81',42,mist)
            txt(640,330,'1²   +   4 × 80 × 81   =   161²',48)
            if i==16:
                txt(640,415,'161 = 7 × 23',35,mint)
                txt(640,520,'1  +  25,920  =  25,921',47,gold)
            else:
                for j,p in enumerate([2,3,5,7,23]):mark(386+j*127,431,p,mint if j<3 else gold)
                txt(640,536,'R′ = 30 × 161 = 4,830',34)
        else:
            txt(640,241,'ε = 1/5',32,mist)
            for j,(lab,z,col) in enumerate([('Square',25921,coral),('Threshold',26347.3267,mint)]):
                y=321+91*j;txt(165,y,lab,27,ice,'b');line(285,y,286+(z-25000)*.49*v,y,col,35)
                txt(1134,y,['25,921','≈ 26,347'][j],26,col,'b','rm')
            txt(640,517,'1.62% short    /    bars start at 25,000',26,ice)
    elif i<23:
        a,b,c=[('δ = ε / (2 + ε)','1/5   →   1/11','25,921 > 4,830^(12/11) ≈ 10,444'),('R^(1 + ε) < c < x','R^(1 + δ) < x^(1 − δ)','(R′)^(1 + δ) ≤ (Rx)^(1 + δ) < x²'),('x² ≤ N','a, b ≤ c < x ≤ N','Only finitely many integer triples fit.'),('For every positive margin','ordinary abc    ⇔    odd-square abc','The reduction proves equivalence only.')][i-19]
        txt(640,253,a,41,mist)
        txt(640,365,b,44,gold)
        txt(640,489,c,32,mint)
        if i==20:txt(640,558,'(1 + ε)(1 − δ) = 1 + δ',24,mist)
    else:
        diagram(145,221,325,1/65,4)
        txt(854,277,'63 + 1 = 64',45)
        txt(854,369,'63² + 256 = 65²',39,gold)
        txt(854,471,'Try a margin of 1/10.',30,mint)
    line(63,595,1217,595);line(63,595,63+1154*t/168,595,mint,3)
    lines=['']
    for word in rows[i].split():
        if face('r',28).getlength(lines[-1]+' '+word)>1146: lines.append('')
        lines[-1]=(lines[-1]+' '+word).strip()
    assert len(lines)<=2,lines
    for j,z in enumerate(lines):txt(640,654-(len(lines)-1)*18+j*37,z,28,ice,'r')
    return im
def stamp(n):return '00:%02d:%02d.000'%(n//60,n%60)
Path('Film.en.vtt').write_text('WEBVTT\n\n'+''.join(stamp(7*i)+' --> '+stamp(7*i+7)+'\n'+s+'\n\n' for i,s in enumerate(rows)))
for i in range(25):frame(i*7+4)
args=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-']
if len(sys.argv)>1:
    for f in Path(sys.argv[1]).read_text().splitlines():args+=['-i',f]
    args+=['-filter_complex','[1:a][2:a][3:a]concat=n=3:v=0:a=1,apad=whole_dur=175[a]','-map','0:v','-map','[a]','-c:a','aac','-b:a','96k','-ac','1']
p=sp.Popen(args+['-threads','4','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','-t','175','Film.mp4'],stdin=sp.PIPE)
for i in range(175*12):p.stdin.write(frame(i/12).tobytes())
p.stdin.close()
if p.wait():raise SystemExit(1)
