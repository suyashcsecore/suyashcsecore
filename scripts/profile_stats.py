"""Render public GitHub data using only Python's standard library."""
import os, json, urllib.request, datetime, html
from collections import Counter
from pathlib import Path

def get(path):
    req = urllib.request.Request("https://api.github.com/"+path, headers={
        "Authorization":"Bearer "+os.environ["GH_TOKEN"],"User-Agent":"profile-analytics"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

def render(repos, today):
    colors=['#59e7b0','#84bcff','#bc9bff','#ffce80','#f89fb0']
    lang=Counter(r['language'] for r in repos if r['language'])
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 382" font-family="DejaVu Sans Mono,monospace"><rect width="960" height="382" rx="18" fill="#0c131a"/>']
    def text(x,y,v,n=16,c='#a7bbce'):
        s.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}">{html.escape(str(v))}</text>')
    text(32,38,'PUBLIC REPOSITORIES   /   EXCLUDING FORKS',17,colors[0])
    text(730,38,str(today)+' UTC',16)
    vals=[('Repositories',len(repos)),('Stars received',sum(r['stargazers_count'] for r in repos)),('Forks received',sum(r['forks_count'] for r in repos)),('Languages',len(lang))]
    for i,(label,v) in enumerate(vals):
        x=32+232*i
        text(x,99,f'{v:,}',38,'#ffffff')
        text(x,128,label)
    s.append('<path stroke="#2b3e50" d="M32 154H928M480 182V350"/>')
    text(32,191,'PRIMARY LANGUAGE  /  REPOS',16,colors[0])
    text(512,191,'RECENT PUSHES  /  UTC',16,colors[1])
    for i,(label,v) in enumerate(lang.most_common(5)):
        y=224+29*i
        text(32,y,label[:17],15,'#eaf2fc')
        s.append(f'<rect x="205" y="{y-11}" width="{180*v/max(lang.values())}" height="10" rx="5" fill="{colors[i]}"/>')
        text(403,y,v)
    for i,r in enumerate(sorted(repos,key=lambda r:r['pushed_at'] or '',reverse=True)[:5]):
        name=r['name']
        text(512,224+29*i,name if len(name)<=28 else name[:27]+'…',15,'#eaf2fc')
        text(830,224+29*i,(r['pushed_at'] or '')[:10],15)
    return ''.join(s)+'</svg>'

if __name__=='__main__':
    owner=os.environ['GITHUB_REPOSITORY_OWNER']
    repos=[]
    page=1
    while True:
        batch=get(f'users/{owner}/repos?type=owner&per_page=100&page={page}')
        repos.extend(r for r in batch if not r['fork'] and not r['private'])
        if len(batch)<100: break
        page+=1
    Path('assets/activity.svg').write_text(render(repos,datetime.datetime.now(datetime.timezone.utc).date()))
