import random,math
random.seed(7)
o=[]
a=o.append
def P(d,f,x=''): a(f'<path d="{d}" fill="{f}" {x}/>')
def mir(d,f,x=''):
    P(d,f,x); a(f'<g transform="translate(1200 0) scale(-1 1)"><path d="{d}" fill="{f}" {x}/></g>')
a('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1600" width="1200" height="1600"><defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1a2e"/><stop offset=".3" stop-color="#5a2a3c"/><stop offset=".52" stop-color="#c4532f"/><stop offset=".68" stop-color="#f2a653"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ffdf9a" stop-opacity=".9"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d97a5"/><stop offset=".35" stop-color="#5a6473"/><stop offset=".7" stop-color="#333b48"/><stop offset="1" stop-color="#20252f"/></linearGradient>
<linearGradient id="bl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f3f5f7"/><stop offset=".48" stop-color="#b9c2cc"/><stop offset=".52" stop-color="#6d7885"/><stop offset="1" stop-color="#95a0ad"/></linearGradient>
<linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2a653" stop-opacity="0"/><stop offset="1" stop-color="#e58a45" stop-opacity=".55"/></linearGradient>
<linearGradient id="bot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0b14" stop-opacity="0"/><stop offset="1" stop-color="#0d0b14" stop-opacity=".9"/></linearGradient>
<pattern id="mail" width="16" height="14" patternUnits="userSpaceOnUse"><rect width="16" height="14" fill="#2a303b"/><path d="M0 7a8 7 0 0 0 16 0M-8 0a8 7 0 0 0 16 0M8 0a8 7 0 0 0 16 0" fill="none" stroke="#77818f" stroke-width="2"/></pattern>
<filter id="b" x="-50%" y="-300%" width="200%" height="700%"><feGaussianBlur stdDeviation="22"/></filter><filter id="s"><feGaussianBlur stdDeviation="5"/></filter>
<clipPath id="face"><path d="M492 400C488 500 498 560 522 606C545 648 575 668 600 668C625 668 655 648 678 606C702 560 712 500 708 400C700 330 500 330 492 400Z"/></clipPath></defs>
<rect width="1200" height="1600" fill="url(#sky)"/><circle cx="600" cy="500" r="620" fill="url(#glow)" opacity=".7"/><circle cx="600" cy="480" r="335" fill="#ffd690"/>''')
for i in range(16):
    a(f'<ellipse cx="{random.randint(0,1200)}" cy="{random.randint(60,760)}" rx="{random.randint(120,300)}" ry="{random.randint(14,38)}" fill="#2b1828" opacity=".28" filter="url(#b)"/>')
P('M0 860L120 740L230 820L340 700L470 850L620 760L780 850L900 690L1010 800L1110 720L1200 810V1200H0Z','#a8482f')
P('M0 950L160 870L300 930L480 860L700 940L880 860L1040 930L1200 860V1200H0Z','#74303a')
# castle
P('M930 900V700h16v-16h14v16h14v-16h14v16h14v-16h14v16h12v70h60v-14h12v14h14v-14h12v14h12V650h14v-16h14v16h14v-16h14v16h20V950H930Z','#4d2333')
for x,y in((965,740),(1160,700),(1070,810)): a(f'<rect x="{x}" y="{y}" width="9" height="24" rx="4" fill="#ffc46b"/>')
a('<rect y="760" width="1200" height="300" fill="url(#fog)"/>')
def army(base,c,n,s,flags):
    P(f'M0 {base}Q300 {base-24} 600 {base}T1200 {base}V1600H0Z',c)
    for i in range(n):
        x=i*1200/n+random.uniform(-6,6);y=base+random.uniform(-8,8)-8
        a(f'<g fill="{c}" stroke="{c}"><circle cx="{x:.0f}" cy="{y-24*s:.0f}" r="{9*s}"/><path d="M{x-14*s:.0f} {y+20}Q{x:.0f} {y-34*s:.0f} {x+14*s:.0f} {y+20}Z"/>')
        l=random.uniform(80,120)*s;t=random.uniform(-10,10)
        a(f'<path d="M{x+13*s:.0f} {y:.0f}L{x+13*s+t:.0f} {y-l:.0f}" stroke-width="{3*s}"/><path d="M{x+13*s+t-5*s:.0f} {y-l:.0f}l{5*s} {-20*s}l{5*s} {20*s}Z"/></g>')
    for x,h in flags:
        a(f'<path d="M{x} {base}V{base-h}" stroke="{c}" stroke-width="7"/>');P(f'M{x} {base-h}q40 -18 75 0t75 -4l-26 36l26 34q-40 16 -75 2t-75 2Z','#8f1f26')
army(1010,'#4a2030',44,.8,[(110,230),(330,190),(800,200)])
army(1110,'#27131f',30,1.25,[(40,330),(985,300)])
# cloak
P('M600 640C480 650 400 700 300 770C200 840 150 1100 110 1600H1090C1050 1100 1000 840 900 770C800 700 720 650 600 640Z','#6d1a22')
P('M900 770C1000 840 1050 1100 1090 1600H820L800 900Z','#430f19')
for d in('M250 850C210 1050 190 1300 180 1600','M310 1000C280 1200 270 1400 265 1600','M960 900C1000 1100 1010 1300 1020 1600'): a(f'<path d="{d}" stroke="#2f0a12" stroke-width="9" fill="none" opacity=".6"/>')
# arms mail, torso
P('M372 860C320 960 320 1080 360 1170C420 1210 500 1180 575 1120L560 1040C500 1060 470 1050 460 1020L480 880Z','url(#mail)')
P('M828 860C880 960 880 1080 840 1170C780 1210 700 1180 625 1120L640 1040C700 1060 730 1050 740 1020L720 880Z','url(#mail)')
P('M828 860C880 960 880 1080 840 1170C780 1210 700 1180 625 1120L640 1040C700 1060 730 1050 740 1020L720 880Z','#0d0b14','opacity=".45"')
P('M420 780C420 960 440 1100 450 1230H750C760 1100 780 960 780 780C700 730 500 730 420 780Z','url(#steel)')
a('<path d="M600 770V1230" stroke="#1a1f28" stroke-width="5"/><path d="M445 830C500 1000 560 1010 600 1010C640 1010 700 1000 755 830" fill="none" stroke="#1a1f28" stroke-width="6"/><path d="M447 822C500 988 560 998 600 998" fill="none" stroke="#c9d1da" stroke-width="3" opacity=".7"/>')
P('M430 1210H770L820 1600H380Z','url(#mail)');P('M770 1210L820 1600H600V1210Z','#0d0b14','opacity=".4"')
P('M432 1200H768V1252H432Z','#3a2218');a('<rect x="432" y="1204" width="336" height="5" fill="#a4713f"/><rect x="432" y="1243" width="336" height="5" fill="#a4713f"/>')
# forearms over torso
P('M345 1110C380 1200 470 1190 590 1120L570 1040C500 1080 440 1080 400 1040Z','url(#steel)','stroke="#171b23" stroke-width="5"')
P('M855 1110C820 1200 730 1190 610 1120L630 1040C700 1080 760 1080 800 1040Z','#363e4b','stroke="#171b23" stroke-width="5"')
for d in('M430 1064L420 1162','M500 1070L510 1152','M770 1064L780 1162','M700 1070L690 1152'): a(f'<path d="{d}" stroke="#b98a4a" stroke-width="7"/>')
# pauldrons
for k,(d) in enumerate(('M300 930C290 830 350 750 460 745C500 790 490 880 470 950C410 920 350 915 300 930Z','M296 960C300 900 340 880 390 885C440 890 470 910 474 960C420 940 350 945 296 960Z','M304 1010C300 960 340 930 390 935C440 940 466 960 468 1006C420 990 350 992 304 1010Z')):
    P(d,'url(#steel)','stroke="#171b23" stroke-width="5"');a(f'<g transform="translate(1200 0) scale(-1 1)"><path d="{d}" fill="{["#39424f","#303844","#29303b"][k]}" stroke="#12151c" stroke-width="5"/></g>')
a('<path d="M318 890C322 820 370 772 445 765" stroke="#eef2f5" stroke-width="6" fill="none" opacity=".75" stroke-linecap="round"/><path d="M886 900C880 820 830 770 760 762" stroke="#ffb562" stroke-width="5" fill="none" opacity=".8" stroke-linecap="round"/>')
# neck, hood
P('M530 590H670V760H530Z','#9a6040')
P('M505 700Q600 770 695 700L720 800Q600 850 480 800Z','url(#mail)')
P('M492 590C440 620 390 690 372 770C430 850 530 880 600 890C560 830 510 760 505 690Z','#a9a7a3');P('M708 590C760 620 810 690 828 770C770 850 670 880 600 890C640 830 690 760 695 690Z','#6f6c6d')
for d in('M470 640C440 700 450 770 540 850','M425 700C410 760 460 810 520 850','M735 640C765 700 750 770 660 850','M778 700C790 760 740 810 690 850'): a(f'<path d="{d}" stroke="#4d4a4e" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
a('<circle cx="600" cy="872" r="25" fill="#b98a4a" stroke="#4a2f16" stroke-width="5"/><path d="M600 856l5 11 12 1-9 8 3 12-11-6-11 6 3-12-9-8 12-1Z" fill="#4a2f16"/>')
# ears, head
P('M494 455C470 440 466 480 474 510C480 535 494 540 502 530Z','#c98a62');P('M706 455C730 440 734 480 726 510C720 535 706 540 698 530Z','#8a5338')
P('M492 400C488 500 498 560 522 606C545 648 575 668 600 668C625 668 655 648 678 606C702 560 712 500 708 400C700 330 500 330 492 400Z','#d79a70')
a('<g clip-path="url(#face)">')
P('M612 330H720V680H600C612 640 606 600 614 560C626 545 624 530 612 505C606 470 622 440 612 400Z','#a96c49')
P('M502 480Q540 515 575 484L570 500Q540 522 510 505Z','#b87b55','opacity=".4"');P('M625 484Q660 515 698 480L690 505Q660 522 630 500Z','#8a5338','opacity=".45"')
# beard
B='M484 455C500 480 506 520 522 548C540 556 560 545 580 537Q600 530 620 537C640 545 660 556 678 548C694 520 700 480 716 455V690H484Z'
P(B,'#1d1614');P('M716 455V690H600V535Q612 534 620 537C640 545 660 556 678 548C694 520 700 480 716 455Z','#0f0b0c')
P('M566 566Q600 556 634 566Q618 592 600 592Q582 592 566 566Z','#a65b4c');a('<path d="M560 567Q582 571 600 569Q618 571 640 567" stroke="#3b1a18" stroke-width="5" fill="none" stroke-linecap="round"/>')
for i in range(110):
    x=random.uniform(505,695);y=random.uniform(596,660)
    a(f'<path d="M{x:.0f} {y:.0f}l{(600-x)*.06:.1f} {random.uniform(9,18):.1f}" stroke="#4a3a34" stroke-width="1.6" opacity=".6"/>')
a('</g>')
# beard outline tufts
P('M520 598C536 650 570 692 600 694C630 692 664 650 680 598C660 640 630 660 600 660C570 660 540 640 520 598Z','#171110')
# nose
P('M588 455C586 490 574 512 570 526C578 540 590 536 600 541C610 536 622 540 630 526C626 512 614 490 612 455Z','#c98a62');P('M602 450H612C614 490 626 512 630 526C622 540 610 536 600 541Z','#945b3d')
a('<path d="M577 531q8 -5 14 3M609 534q6 -8 14 -3" stroke="#4a2718" stroke-width="4" fill="none" stroke-linecap="round"/>')
# eyes
for x in(546,654):
    a(f'<path d="M{x-28} 464Q{x} 443 {x+28} 463Q{x} 480 {x-28} 464Z" fill="#efe4d8"/><circle cx="{x}" cy="461" r="11" fill="#3b2114"/><circle cx="{x}" cy="461" r="5" fill="#0a0606"/><circle cx="{x-4}" cy="457" r="3" fill="#fff"/><path d="M{x-31} 464Q{x} 440 {x+31} 463" stroke="#1a100d" stroke-width="6" fill="none" stroke-linecap="round"/>')
P('M504 432C522 414 552 420 588 443L584 456C552 440 528 432 504 441Z','#17100f');P('M696 432C678 414 648 420 612 443L616 456C648 440 672 432 696 441Z','#0d0909')
a('<path d="M593 424V442M607 424V440" stroke="#8a5338" stroke-width="3.5" stroke-linecap="round"/><path d="M540 385Q600 376 660 385" stroke="#b87b55" stroke-width="3" fill="none"/>')
# scar
a('<path d="M520 486L534 522" stroke="#f0c2a0" stroke-width="4" stroke-linecap="round"/>')
# hair
P('M484 462C470 400 474 350 500 318L488 312L516 298L510 280L544 284L552 262L584 276L604 254L626 274L656 262L664 284L698 284L692 306L716 316L706 328C730 360 728 410 716 462C708 440 706 410 700 388C680 360 660 352 640 354L622 344L604 358L584 344L562 360L544 350C516 362 502 380 498 400C494 420 490 440 484 462Z','#1c1514')
for i in range(26):
    x=random.uniform(510,692);y=random.uniform(292,335);a(f'<path d="M{x:.0f} {y+18:.0f}q{(x-600)*.05:.1f} -14 {(x-600)*.16:.1f} -26" stroke="#5a4438" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>')
a('<path d="M716 330C730 370 727 410 718 450" stroke="#ffb562" stroke-width="4" fill="none" opacity=".9"/>')
# sword
P('M572 1220H628V1600H572Z','url(#bl)');a('<rect x="594" y="1220" width="12" height="380" fill="#596472"/>')
P('M430 1206Q420 1190 440 1186H760Q780 1190 770 1206Q760 1232 740 1222L640 1226H560L460 1222Q440 1232 430 1206Z','#b98a4a','stroke="#4a2f16" stroke-width="5"')
a('<path d="M448 1196H750" stroke="#f3d08c" stroke-width="4"/><rect x="580" y="1010" width="40" height="178" fill="#3a2218"/><circle cx="600" cy="985" r="31" fill="#b98a4a" stroke="#4a2f16" stroke-width="5"/><circle cx="600" cy="985" r="13" fill="#8f1f26"/>')
# gloves
def hand(y,flip,c):
    t='transform="translate(1200 0) scale(-1 1)"' if flip else ''
    a(f'<g {t}><path d="M530 {y}Q540 {y-14} 565 {y-10}H630Q650 {y} 646 {y+28}Q648 {y+62} 622 {y+72}H560Q532 {y+66} 526 {y+40}Z" fill="{c}" stroke="#140d0b" stroke-width="5"/>')
    for j in range(1,4): a(f'<path d="M574 {y-8+j*20}H645" stroke="#140d0b" stroke-width="4"/>')
    a('</g>')
hand(1100,True,'#3d271c');hand(1032,False,'#5a3a28')
a('<rect y="1250" width="1200" height="350" fill="url(#bot)"/>')
for i in range(130):
    x=random.randint(0,1200);y=random.randint(200,1580);r=random.uniform(1.2,4.6)
    if 460<x<740 and 240<y<720: continue
    a(f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{random.choice(["#ffd27a","#ff9a3d","#ff6a2a"])}" opacity="{random.uniform(.5,1):.2f}"/>')
a('</svg>')
open('warrior.svg','w').write('\n'.join(o))
