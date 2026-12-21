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
    mint,blue,amber,white,muted='#60e8bd','#80c7ff','#ffca88','#f4f8ff','#aec2d8'
    s=['''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="1536" viewBox="0 0 960 1536" font-family="DejaVu Sans Mono, monospace">
    <defs><linearGradient id="bar" x2="0" y2="1"><stop stop-color="#61eac2"/><stop offset="1" stop-color="#287b94"/></linearGradient></defs>
    <style>
    @keyframes reveal{from{transform:scaleY(0)}to{transform:scaleY(1)}}
    @keyframes fill{from{transform:scaleX(0)}to{transform:scaleX(1)}}
    @keyframes blink{50%{opacity:.35}}
    @media (prefers-reduced-motion:no-preference){
    .column{transform-box:fill-box;transform-origin:center bottom;animation:reveal .8s ease-out backwards}
    .meter{transform-box:fill-box;transform-origin:left center;animation:fill 1.2s ease-out backwards}
    .beacon{animation:blink 3s ease-in-out infinite}}
    </style>''']
    def box(x,y,w,h,c,r=6,cls='',delay=0):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}" class="{cls}" style="animation-delay:{delay}s"/>')
    def txt(x,y,v,size=16,c=muted,anchor='start',weight=400):
        s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{c}" font-weight="{weight}">{html.escape(str(v))}</text>')
    def limited(v,n):
        return v if len(v)<=n else v[:n-1]+'…'
    query = '''query($login:String!){user(login:$login){contributionsCollection{
      totalCommitContributions totalPullRequestContributions totalIssueContributions
      totalRepositoriesWithContributedCommits contributionCalendar{weeks{contributionDays{date contributionCount}}}
    }}}'''
    req = urllib.request.Request('https://api.github.com/graphql',
        data=json.dumps(dict(query=query, variables=dict(login=owner))).encode(),
        headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=30) as response:
        stats=json.load(response)['data']['user']['contributionsCollection']
    days=[d['contributionCount'] for week in stats['contributionCalendar']['weeks'] for d in week['contributionDays']][-365:]
    sizes=Counter()
    for repo in repos:
        sizes.update(get('repos/'+repo['full_name']+'/languages'))
    for x in [0,486]:
        for y in [0,247]:
            box(x,y,474,235,'#0d1726',16)
    txt(22,36,'Suyash Mishra · GitHub',21,mint,weight=700)
    for i,(key,label) in enumerate([('totalCommitContributions','Commits'),('totalPullRequestContributions','Pull requests'),('totalIssueContributions','Issues opened'),('totalRepositoriesWithContributedCommits','Repos with commits')]):
        txt(22,76+i*32,label,16,white)
        txt(259,76+i*32,stats[key],18,blue,'end',700)
    txt(22,211,'Past year',15)
    def ring(cx,cy,r,n,share):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#243854" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{mint}" stroke-width="7" pathLength="100" stroke-dasharray="{100*share} 100" transform="rotate(-90 {cx} {cy})"/>')
        txt(cx,cy+9,n,26,white,'middle',700)
    ring(365,116,53,sum(bool(n) for n in days),sum(bool(n) for n in days)/len(days))
    txt(365,202,'Active days',15,mint,'middle')
    txt(508,36,'Most used languages',21,mint,weight=700)
    colors=[blue,'#ff956e','#ffdf69','#b399ff',mint,'#ee90bd']
    items=sizes.most_common(6)
    if len(sizes)>6: items=items[:5]+[('Other',sum(sizes.values())-sum(v for _,v in items[:5]))]
    x=508
    for i,(name,num) in enumerate(items):
        share=num/sum(sizes.values())
        width=430*share
        box(x,59,width,13,colors[i],1,'meter')
        x+=width
        left=508+218*(i%2)
        y=108+37*(i//2)
        box(left,y-10,10,10,colors[i],5)
        txt(left+16,y,limited(name,14),14,white)
        txt(left+206,y,f'{share:.1%}',14,colors[i],'end')
    txt(508,216,'By code bytes · public non-forks',14)
    longest=run=0
    for n in days:
        run=run+1 if n else 0
        longest=max(longest,run)
    current=0
    for n in reversed(days if days[-1] else days[:-1]):
        if not n: break
        current+=1
    txt(22,284,'Contributions · 365 days',20,mint,weight=700)
    ring(237,360,43,current,current/max(1,longest))
    for x,n,label in [(82,sum(days),'Total'),(237,None,'Current streak'),(392,longest,'Longest streak')]:
        if n is not None: txt(x,370,n,29,white,'middle',700)
        txt(x,439,label,15,mint if n is None else muted,'middle')
    recent=days[-30:]
    txt(508,284,'Daily contributions',20,mint,weight=700)
    txt(936,284,'30 days',15,blue,'end')
    peak=max(recent)
    txt(508,318,f'{sum(recent)} total   /   {peak} peak',16,white)
    for i,n in enumerate(recent):
        h=98*n/max(1,peak)
        box(509+i*14.3,438-h,10,max(h,2),mint if n else '#37485f',3,'column',i*.02)
    txt(508,465,(today-datetime.timedelta(days=29)).isoformat(),14)
    txt(936,465,today.isoformat(),14,muted,'end')
    s.append('<g transform="translate(0 496)">')
    box(0,0,960,1040,'#0b131e',18)
    box(28,26,11,11,mint,6,'beacon')
    txt(53,38,'PUBLIC REPOSITORIES   /   FORKS EXCLUDED',17,mint)
    txt(931,38,f'{today} UTC',16,muted,'end')
    langs=Counter(r['language'] for r in repos if r['language'])
    data=[('Repositories',len(repos)),('Stars received',sum(r['stargazers_count'] for r in repos)),('Forks received',sum(r['forks_count'] for r in repos)),('Languages',len(langs))]
    for i,(label,value) in enumerate(data):
        x=26+230*i
        box(x,62,218,100,'#162434',10)
        txt(x+17,109,f'{value:,}',34,[mint,amber,blue,white][i],weight=700)
        txt(x+17,140,label,17)
    def month(d): return d.year*12+d.month-1
    months=[datetime.date(m//12,m%12+1,1) for m in range(month(today)-11,month(today)+1)]
    counts=Counter(r['created_at'][:7] for r in repos)
    series=[counts[str(m)[:7]] for m in months]
    txt(29,205,'New repositories by month',21,white,weight=700)
    txt(927,205,f'{sum(series)} total  /  {months[0]:%b %Y} – {today:%b %Y}',16,mint,'end')
    for i,(m,count) in enumerate(zip(months,series)):
        x=62+i*76
        h=round(count*100/max(1,max(series)))
        box(x-19,252,38,100,'#142433',5)
        if h: box(x-19,352-h,38,h,'url(#bar)',5,'column',i*.05)
        txt(x,242,count,17,white,'middle')
        txt(x,379,m.strftime('%b'),16,muted,'middle')
    box(28,402,904,1,'#2a4058')
    txt(28,443,'Primary language',20,white,weight=700)
    txt(443,443,'Repos',15,muted,'end')
    txt(500,443,'Recent pushes',20,white,weight=700)
    txt(931,443,'UTC',15,muted,'end')
    for i,(name,n) in enumerate(langs.most_common(5)):
        y=484+i*33
        txt(28,y,limited(name,16),16,white)
        box(202,y-11,182,10,'#23364c')
        box(202,y-11,round(182*n/max(langs.values()),2),10,[mint,blue,amber,'#c6abff','#fd99ad'][i],5,'meter',i*.09)
        txt(443,y,n,16,white,'end')
    pushed=sorted((r for r in repos if r['pushed_at']),key=lambda r:r['pushed_at'],reverse=True)
    for i,r in enumerate(pushed[:5]):
        txt(500,484+33*i,limited(r['name'],29),16,white)
        txt(931,484+33*i,r['pushed_at'][:10],15,blue,'end')
    box(26,650,908,69,'#142433',10)
    txt(44,692,'Repos with pushes',17,white)
    for i,days in enumerate((7,30,90)):
        start=(today-datetime.timedelta(days=days-1)).isoformat()
        total=sum(r['pushed_at'][:10]>=start for r in pushed)
        txt(310+i*211,692,f'{days}d   {total}',20,[mint,blue,amber][i],weight=700)
    txt(28,766,'TIME FROM CREATION TO LATEST PUSH',19,mint,weight=700)
    txt(930,766,'UTC calendar days',15,muted,'end')
    def span(r):
        date = datetime.date.fromisoformat
        return (date(r['pushed_at'][:10])-date(r['created_at'][:10])).days
    valid = sorted((r for r in pushed if span(r) >= 0),key=span,reverse=True)
    for i,(low,high,label) in enumerate([(0,1,'Same day'),(1,7,'1–6 days'),(7,30,'7–29 days'),(30,10**9,'30+ days')]):
        n=sum(low<=span(r)<high for r in valid)
        y=821+i*50
        txt(28,y,label,16,white)
        box(150,y-13,235,13,'#26384a')
        box(150,y-13,round(235*n/max(len(valid),1)),13,[blue,mint,amber,'#c3afff'][i],6,'meter')
        txt(441,y,n,18,white,'end')
    txt(492,812,'Longest spans',17,blue,weight=700)
    for i,r in enumerate(valid[:4]):
        txt(492,851+i*37,limited(r['name'],30),16,white)
        txt(930,851+i*37,f'{span(r)} days',16,amber,'end')
    txt(28,1012,'Elapsed time includes gaps between pushes and automated updates.',15,muted)
    return ''.join(s)+'</g></svg>'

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
