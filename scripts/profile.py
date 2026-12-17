from pathlib import Path
from datetime import date
from collections import Counter
from html import escape
import json, os
os.chdir(Path(__file__).resolve().parents[1])
Path('ink').mkdir(exist_ok=True)
photo=Path('portrait.txt').read_text().splitlines()
source=Path('data/contributions.json')
data=json.loads(source.read_text()) if source.exists() else None
def t(x,y,s,n=16,k=''):
    return f'<text x="{x}" y="{y}" font-size="{n}" class="{k}">{escape(str(s))}</text>'
def pic(key,alt,w=100):
    return f'<picture><source media="(prefers-color-scheme: dark)" srcset="./ink/{key}-dark.svg"><img width="{w}%" src="./ink/{key}-light.svg" alt="{alt}"></picture>'
for mode,bg,fg in [('light','#f6f6f6','#101010'),('dark','#111111','#fafafa')]:
    def card(key,w,h,body):
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="{fg}"><style>'+"""
        text{font-family:monospace;white-space:pre}
        .display,.italic{font-family:Georgia,'Times New Roman',serif;letter-spacing:-.045em}
        .italic{font-style:italic}.right{text-anchor:end}.soft{opacity:.68}
        .rise{animation:rise .7s both}.row{animation:show .32s both}
        .bar{transform-box:fill-box;transform-origin:bottom;animation:grow .75s both}
        @keyframes grow{from{transform:scaleY(0)}}
        @keyframes rise{from{opacity:0;transform:translateY(13px)}}
        @keyframes show{from{opacity:0}}
        @media(prefers-reduced-motion:reduce){*{animation:none!important}}
        </style>"""+f'<rect width="{w}" height="{h}" rx="16" fill="{bg}"/>{body}</svg>'
        Path(f'ink/{key}-{mode}.svg').write_text(svg)
    art=''
    if photo:
        for y,line in enumerate(photo):
            import itertools
            chunks=[]
            for ch,run in itertools.groupby(line):
                i='@%#WM8xo+;:,. '.index(ch)
                strength=(1-i/13)**1.65 if mode=='light' else min(1,.16+.84*(i/8)**1.1)
                symbol='@#MW'[i%4] if i<13 else ' '
                chunks.append(f'<tspan fill-opacity="{strength:.2f}">{symbol*len(list(run))}</tspan>')
            line=''.join(chunks)
            art+=f'<text x="480" y="{22+y*4}" class="row" style="animation-delay:{18*y}ms" xml:space="preserve" letter-spacing="-.36" font-weight="bold" font-size="4.6" textLength="384" lengthAdjust="spacingAndGlyphs">{line}</text>'
    card('name',900 if photo else 480,422,t(34,46,'@aswinbinu006   /   NAGPUR, IN',18,'soft')+t(28,178,'Aswin',144,'display rise')+t(32,294,'Binu.',144,'italic rise')+t(34,352,'AI & Machine Learning',26)+t(34,389,'SIT Nagpur  ·  CSE 2028',20,'soft')+art)
    tiles=[('build','Build','AI projects','M48 90L17 114L48 138M85 90L116 114L85 138M76 77L57 151'),('lead','Lead','CSI events','M20 142L65 78L110 142ZM42 112H88'),('learn','Learn','ML studies','M16 84L65 101L114 84V133L65 150L16 133ZM65 101V150')]
    for i,(key,label,caption,path) in enumerate(tiles):
        card(key,290,270,t(20,35,f'0{i+1}',19)+t(267,40,'↗',32,'right')+f'<path class="rise" d="{path}" fill="none" stroke="{fg}" stroke-width="4"/>'+t(18,216,label,63,'italic')+t(21,249,caption,21))
    if data:
        weeks=data['weeks']
        totals=Counter()
        graph=t(24,40,f"{data['total']:,} contributions",26)+t(875,40,'PAST YEAR',17,'right')
        step=850/len(weeks)
        for i,week in enumerate(weeks):
            for d in week['contributionDays']:
                n=d['contributionCount']
                dt=date.fromisoformat(d['date'])
                totals[dt.replace(day=1)]+=n
                opacity=[.075,.3,.52,.75,1][min(4,n.bit_length())]
                graph+=f'<rect class="row" style="animation-delay:{i*15}ms" x="{25+i*step:.2f}" y="{64+(dt.weekday()+1)%7*16}" width="13" height="13" rx="3" fill-opacity="{opacity}"><title>{dt} · {n}</title></rect>'
        card('year',900,196,graph)
        peak=max(totals.values())
        bars=t(24,38,'Monthly contributions',24)+t(876,38,'Partial first and last months',15,'right')
        width=850/len(totals)
        for i,(month,n) in enumerate(sorted(totals.items())):
            x=25+i*width
            h=102*n/max(1,peak)
            bars+=f'<rect class="bar" style="animation-delay:{i*45}ms" x="{x}" y="{188-h}" width="{width-10}" height="{h}" rx="4" fill-opacity="{1 if n==peak else .37}"/>'+t(x,179-h,n,17)+t(x,215,month.strftime('%b'),17)
        card('months',900,235,bars)
repo='https://github.com/aswinbinu006'
intro=pic('name','Aswin Binu · AI and Machine Learning · SIT Nagpur',100 if photo else 53)
if not photo:
    intro+=' <img src="https://avatars.githubusercontent.com/u/177090602?v=4" width="44%" alt="Aswin’s GitHub avatar">'
blocks=[intro,'[Portfolio](https://aswin-binu.vercel.app)　·　[LinkedIn](https://www.linkedin.com/in/aswin-binu-587978320/)　·　[Repositories]('+repo+'?tab=repositories)']
if data:
    blocks.extend([pic('year','Daily contributions over the past year'),pic('months','Monthly contribution totals')])
links=[repo+'?tab=repositories','https://www.linkedin.com/in/aswin-binu-587978320/',repo+'/Aswin-Binu-24070521222-Machine-Learning']
blocks.append(' '.join(f'<a href="{url}">{pic(key,label+" — "+cap,32)}</a>' for (key,label,cap,_),url in zip(tiles,links)))
blocks.append(f"""### What I’m coding

[**CareerPilot AI**]({repo}/CareerPilot)　 Career planning for students  
[**LearnPath AI**]({repo}/LearnPath-AI-)　 Personalised learning paths  
[**FinSight AI**]({repo}/FinSight-AI)　 Financial analysis

`Python`　`C`　`HTML / CSS`　`Git`""")
Path('README.md').write_text('\n\n'.join(blocks)+'\n')
