from pathlib import Path
from collections import defaultdict
from xml.sax.saxutils import escape
import json
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data'; C=ROOT/'cards'; C.mkdir(exist_ok=True)
data=json.loads((D/'contributions.json').read_text()) if (D/'contributions.json').exists() else None

def txt(x,y,s,size=16,cls='fg'):
 return f'<text x="{x}" y="{y}" font-size="{size}" xml:space="preserve" class="{cls}">{escape(str(s))}</text>'
def card(name,h,body):
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{h}" viewBox="0 0 800 {h}" role="img"><title>{escape(name)}</title><style>
 .bg{{fill:#0a0a0a}} .border{{stroke:#404040}} .fg{{fill:#e5e5e5}} .muted{{fill:#a3a3a3}} .accent{{fill:#ffffff}} .empty{{fill:#202020}} .bar{{fill:#a3a3a3}} .level1{{fill:#454545}} .level2{{fill:#737373}} .level3{{fill:#a3a3a3}} .level4{{fill:#ffffff}} text{{font-family:monospace}} .reveal{{animation:reveal .9s ease-out both}} .cursor{{animation:blink 1.4s step-end infinite}} @keyframes reveal{{from{{opacity:0;transform:translateY(5px)}}to{{opacity:1;transform:translateY(0)}}}} @keyframes blink{{50%{{opacity:0}}}} @media(prefers-color-scheme:light){{.bg{{fill:#ffffff}} .border{{stroke:#d4d4d4}} .fg{{fill:#171717}} .muted{{fill:#525252}} .accent{{fill:#111111}} .empty{{fill:#eeeeee}} .bar{{fill:#525252}} .level1{{fill:#cccccc}} .level2{{fill:#999999}} .level3{{fill:#555555}} .level4{{fill:#111111}}}} @media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><rect x="1" y="1" width="798" height="{h-2}" rx="12" class="bg border" fill="none"/><g class="reveal">{body}</g></svg>'''
 (C/f'{name}.svg').write_text(svg+'\n')
portrait=''
if (D/'avatar.jpg').exists():
 from PIL import Image, ImageOps
 im=ImageOps.autocontrast(ImageOps.grayscale(Image.open(D/'avatar.jpg'))).resize((34,20))
 chars=' .:-=+*#%@'
 for y in range(20): portrait+=txt(555,49+y*8,''.join(chars[im.getpixel((x,y))*9//255] for x in range(34)),7,'accent')
else:
 portrait=txt(555,100,'[ avatar loads on sync ]',12,'muted')
card('hero',240,txt(25,30,'●  ASWIN.DEV / TERMINAL OS v1.1',14,'accent')+txt(25,65,'$ whoami',16,'muted')+txt(25,110,'ASWIN BINU',38,'accent')+txt(25,140,'AI & ML engineering student',19)+txt(25,168,'SIT Nagpur | B.Tech CSE | 2028',15,'muted')+txt(25,205,'$ build --learn --lead',17,'accent')+'<rect x="250" y="192" width="9" height="16" class="accent cursor"/>'+portrait)
for name,head,lines in [('build','01 / BUILD',['AI-powered applications','Practical machine learning projects']),('learn','02 / LEARN',['Python, C and machine learning','Exploring applied AI engineering']),('lead','03 / LEAD',['Student technical community','CSI event organisation']),('projects','04 / SELECTED PROJECTS',['CareerPilot AI — career assistance','FinSight AI — financial intelligence','LearnPath AI — personalised learning','Resume Screener — resume analysis']),('tech-stack','05 / TOOLKIT',['Python  |  C  |  HTML  |  CSS','Machine Learning  |  Git  |  GitHub']),('footer','$ exit 0',['Designed to build. Built to evolve.'])]:
 card(name,60+28*len(lines),txt(25,32,head,17,'accent')+''.join(txt(25,62+i*28,l,16) for i,l in enumerate(lines)))
if not data:
 for name in ['contributions','monthly-activity','stats']: card(name,100,txt(25,32,'$ '+name,17,'accent')+txt(25,67,'Awaiting first GitHub Actions sync.',16,'muted'))
else:
 weeks=data['weeks']; monthly=defaultdict(int); cells=''
 for i,w in enumerate(weeks):
  for day in w['contributionDays']:
   from datetime import date
   n=day['contributionCount']; monthly[day['date'][:7]]+=n; j=(date.fromisoformat(day['date']).weekday()+1)%7
   color='level'+str(min(3,(n-1)//3)+1) if n else None
   cells+=f'<rect x="{25+i*14}" y="{60+j*14}" width="11" height="11" rx="2" '+(f'class="{color}"' if color else 'class="empty"')+f'><title>{day["date"]}: {n}</title></rect>'
 card('contributions',190,txt(25,32,'$ contribution calendar / rolling year',17,'accent')+cells+txt(25,178,f'{data["total"]} contributions reported by GitHub',14,'muted'))
 bars=''; peak=max(monthly.values(),default=1) or 1
 for i,(m,n) in enumerate(sorted(monthly.items())):
  h=100*n/peak; x=25+i*58
  bars+=f'<rect x="{x}" y="{155-h}" width="35" height="{h}" rx="3" class="bar"><title>{m}: {n}</title></rect>'+txt(x,175,m[2:],10,'muted')+txt(x,150-h,n,11)
 card('monthly-activity',195,txt(25,32,'$ monthly activity / partial edge months',17,'accent')+bars)
 card('stats',120,txt(25,32,'$ github --stats',17,'accent')+txt(25,65,f'{data["repositories"]} public repositories  |  {data["total"]} contributions',20)+txt(25,95,'Synced '+data['updated'][:10]+' UTC',13,'muted'))
