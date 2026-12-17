import os, json, urllib.request
from pathlib import Path
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[1]
(ROOT/'data').mkdir(exist_ok=True)
query='''query($login:String!){user(login:$login){login repositories(privacy:PUBLIC,ownerAffiliations:[OWNER]){totalCount} contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'''
token=os.environ['GH_TOKEN']
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':'aswinbinu006'}}).encode(),headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'aswin-profile'})
with urllib.request.urlopen(req,timeout=30) as r: result=json.load(r)
if result.get('errors'): raise RuntimeError(result['errors'])
u=result['data']['user']; cal=u['contributionsCollection']['contributionCalendar']
# Keep only public-facing calendar information; never save credentials.
output={'updated':datetime.now(timezone.utc).isoformat(),'repositories':u['repositories']['totalCount'],'total':cal['totalContributions'],'weeks':cal['weeks']}
(ROOT/'data/contributions.json').write_text(json.dumps(output,indent=2)+'\n')
