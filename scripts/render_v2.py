"""Generate visually restrained SVGs and inject real GitHub contribution activity.

README.template.md is the source. No fictional stats are ever generated.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import date
from html import escape
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)

PALETTES = {
    'dark': {'bg': '#0c0c0d', 'panel': '#171719', 'line': '#313136', 'grid': '#222225',
             'fg': '#f6f6f7', 'muted': '#a3a3a8', 'soft': '#69696f', 'chip': '#242427',
             'levels': ['#222225', '#45454a', '#74747b', '#aaaab1', '#ededf0']},
    'light': {'bg': '#ffffff', 'panel': '#f6f6f7', 'line': '#e0e0e4', 'grid': '#ededf0',
              'fg': '#18181b', 'muted': '#63636a', 'soft': '#85858c', 'chip': '#ededf0',
              'levels': ['#efeff1', '#cfcfd3', '#a9a9af', '#74747b', '#29292d']},
}

STYLE = '''<style>
 text{font-family:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace}
 .intro{animation:appear .9s ease-out both}
 .cursor{animation:blink 1.2s step-end infinite}
 .pulse{animation:pulse 2.7s ease-in-out infinite}
 @keyframes appear{from{opacity:0;transform:translateY(7px)}to{opacity:1;transform:translateY(0)}}
 @keyframes blink{50%{opacity:0}}
 @keyframes pulse{50%{opacity:.45}}
 @media (prefers-reduced-motion:reduce){*{animation:none!important}}
 </style>'''

def text(x, y, words, size, color, weight='400', extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" {extra}>{escape(str(words))}</text>'

def start(width, height, label, p):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">' + STYLE + f'<rect width="{width}" height="{height}" rx="18" fill="{p["bg"]}"/><rect x=".75" y=".75" width="{width-1.5}" height="{height-1.5}" rx="17" fill="none" stroke="{p["line"]}"/>'

def avatar_ascii():
    avatar = ROOT / 'data' / 'avatar.jpg'
    if not avatar.exists():
        # Distinctive abstract ASCII art; not misrepresented as the user's likeness.
        return [
        '       .::--::.       ',
        '    .-==========-.    ',
        '   :=+**********+=:   ',
        '  :+**##*++++*##**+:  ',
        '  =*##*        *##*=  ',
        '  +*##   [] []  ##*+  ',
        '  =*##          ##*=  ',
        '  :+##   ____   ##+:  ',
        '   =**#        #**=   ',
        '   :+**######**+:    ',
        '     .-======-.      ',
        '       //||\\        ',
        '     ////||\\\\      ',
        '   ..//..||..\\..    ',
        ]
    from PIL import Image, ImageOps
    with Image.open(avatar) as src:
        img=ImageOps.autocontrast(ImageOps.grayscale(src)).resize((27,17))
        chars=' .,:;irsXA253hMHGS#9B&@'
        return [''.join(chars[min(len(chars)-1,int(img.getpixel((x,y))*(len(chars)-1)/255))] for x in range(img.width)) for y in range(img.height)]

def render_hero(mode):
    p=PALETTES[mode]
    parts=[start(1000,305,'Aswin Binu — AI and machine learning developer',p)]
    parts += [f'<path d="M0 51 H1000" stroke="{p["line"]}"/>',
        f'<circle cx="30" cy="26" r="4" fill="{p["muted"]}" class="pulse"/>',
        f'<circle cx="46" cy="26" r="4" fill="{p["soft"]}"/>',
        f'<circle cx="62" cy="26" r="4" fill="{p["line"]}"/>',
        text(86,31,'aswin@github  ~ / profile',13,p['muted']),
        text(971,31,'v2.0',12,p['soft'],extra='text-anchor="end"'),
        '<g class="intro">',
        text(38,94,'$ whoami',17,p['muted']),
        text(35,162,'ASWIN BINU',57,p['fg'],'700',extra='letter-spacing="-2"'),
        text(39,201,'AI / ML ENGINEERING',19,p['muted'],'500',extra='letter-spacing="1"'),
        text(39,231,'Building practical AI tools and thoughtful software.',15,p['muted']),
        f'<path d="M39 252 H604" stroke="{p["line"]}"/>',
        text(39,278,'PYTHON  /  MACHINE LEARNING  /  DEVELOPMENT',12,p['soft'],extra='letter-spacing=".3"'),
        f'<rect x="627" y="67" width="339" height="211" rx="10" fill="{p["panel"]}" stroke="{p["line"]}"/>',
        text(648,89,'avatar.txt',12,p['soft']),
        f'<path d="M648 102 H946" stroke="{p["line"]}"/>',
        ]
    portrait=avatar_ascii()
    font=9 if len(portrait)>15 else 10
    line_gap=8.5 if len(portrait)>15 else 9.4
    top=112 if len(portrait)>15 else 111
    for i,line in enumerate(portrait):
        parts.append(text(672,top+i*line_gap,line,font,p['muted'],extra='xml:space="preserve"'))
    parts += [text(648,265,'ASCII / GENERATED',10,p['soft'],extra='letter-spacing="1"'),'</g>', '</svg>']
    (ASSETS/f'hero-{mode}.svg').write_text(''.join(parts)+'\n',encoding='utf-8')

def render_activity(data,mode):
    p=PALETTES[mode]
    weeks=data['weeks']
    total=data['total']
    parts=[start(1000,244,f'Contribution activity — {total} contributions in rolling year',p),
       text(30,39,'CONTRIBUTION ACTIVITY',16,p['fg'],'700'),
       text(969,39,f'{total:,} contributions · last 12 months',13,p['muted'],extra='text-anchor="end"'),
       f'<path d="M30 56 H970" stroke="{p["line"]}"/>']
    # Seven rows, one for each day of the week. 53 weeks scaled to the panel width.
    n=max(len(weeks),1)
    step=min(17,920/n)
    cell=min(12.5,step-3)
    origin_x=40+(920-step*n)/2
    for wi,week in enumerate(weeks):
        for day in week.get('contributionDays',[]):
            count=int(day['contributionCount'])
            dow=(date.fromisoformat(day['date']).weekday()+1)%7
            level=0 if count==0 else min(4,1+int(math.log2(count+1)//2))
            x=origin_x+wi*step; y=84+dow*17
            parts.append(f'<rect x="{x:.1f}" y="{y}" width="{cell:.1f}" height="12.5" rx="2.3" fill="{p["levels"][level]}"><title>{escape(day["date"])}: {count} contributions</title></rect>')
    parts += [text(40,223,'LESS',11,p['soft'])]
    for idx,color in enumerate(p['levels']):
        parts.append(f'<rect x="{92+idx*17}" y="212" width="12" height="12" rx="2" fill="{color}"/>')
    parts += [text(186,223,'MORE',11,p['soft']),text(968,223,'SOURCE: GITHUB CONTRIBUTIONS API',11,p['soft'],extra='text-anchor="end"'),'</svg>']
    (ASSETS/f'activity-{mode}.svg').write_text(''.join(parts)+'\n',encoding='utf-8')

for theme in PALETTES:
    render_hero(theme)

template=(ROOT/'README.template.md').read_text(encoding='utf-8')
activity=''
jsonfile=ROOT/'data/contributions.json'
if jsonfile.exists():
    data=json.loads(jsonfile.read_text(encoding='utf-8'))
    if data.get('weeks') and isinstance(data.get('total'),int):
        for theme in PALETTES:
            render_activity(data,theme)
        activity='''### GitHub activity

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg">
    <img alt="GitHub contribution activity over the last year" src="./assets/activity-light.svg" width="100%">
  </picture>
</div>
'''
start_marker='<!-- ACTIVITY:START -->'
end_marker='<!-- ACTIVITY:END -->'
assert template.count(start_marker)==1 and template.count(end_marker)==1
readme=template.replace(start_marker+'\n'+end_marker,start_marker+'\n'+activity+end_marker)
(ROOT/'README.md').write_text(readme,encoding='utf-8')
print('Generated monochrome hero and '+('verified activity cards' if activity else 'README without unverified activity placeholders'))
