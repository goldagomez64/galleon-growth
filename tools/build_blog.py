import json,re,os,html
import pathlib
R=str(pathlib.Path(__file__).resolve().parent.parent/'galleon-growth-website'/'galleon-growth')
res=open(f'{R}/resources.html').read()
top=res[:res.index('<header class="band pagehead">')]
bottom=res[res.index('<section class="band final">'):]
def page(top,body,bottom,title,desc,prefix=''):
    t=re.sub(r'<title>.*?</title>',f'<title>{html.escape(title)}</title>',top)
    t=re.sub(r'<meta name="description" content=".*?">',f'<meta name="description" content="{html.escape(desc,quote=True)}">',t)
    t=t.replace(' aria-current="page"','')
    s=t+body+bottom
    if prefix:
        # fix relative links for pages in /blog/
        s=re.sub(r'(href|src)="(?!https?:|#|mailto:|/|\.\./)([^"]*)"',lambda m:f'{m.group(1)}="../{m.group(2)}"',s)
    return s

posts=json.load(open(f'{R}/blog/posts.json'))
# post pages
for p in posts:
    body=open(f'{R}/blog/src/{p["slug"]}.html').read()
    art=f'''<header class="band pagehead">
  <div class="wrap narrow">
    <p class="kicker"><a href="../blog.html">Blog</a> · {html.escape(p["category"])} · {p["date_label"]}</p>
    <h1 style="margin-top:18px">{html.escape(p["title"])}</h1>
    <p class="lead">{html.escape(p["excerpt"])}</p>
    <p class="byline">By Golda Gomez · {p["read"]} min read</p>
  </div>
</header>

<article class="band">
  <div class="wrap narrow prose">
{body}
  </div>
</article>

'''
    open(f'{R}/blog/{p["slug"]}.html','w').write(page(top,art,bottom,p["title"]+" · Galleon Growth",p["excerpt"],prefix='../'))
# blog index
cards="".join(f'<article class="card post"><small>{html.escape(p["category"])} · {p["date_label"]}</small><h3><a href="blog/{p["slug"]}.html">{html.escape(p["title"])}</a></h3><p>{html.escape(p["excerpt"])}</p><a class="more" href="blog/{p["slug"]}.html">Read article →</a></article>' for p in posts)
idx=f'''<header class="band pagehead">
  <div class="wrap">
    <p class="kicker">Blog</p>
    <h1 style="margin-top:18px">Marketing, AI and growth, <em style="color:var(--rose)">explained simply.</em></h1>
    <p class="lead">Practical articles for founders, startups and small businesses. No jargon, no fluff.</p>
  </div>
</header>

<section class="band" id="posts">
  <div class="wrap">
    <div class="grid3 posts">{cards}</div>
  </div>
</section>

'''
s=page(top,idx,bottom,"Blog · Galleon Growth","Practical articles on marketing, AI and growth for founders, startups and small businesses.")
s=s.replace('<a href="resources.html">Resources</a>','<a href="resources.html" aria-current="page">Resources</a>',1)
open(f'{R}/blog.html','w').write(s)
# resources latest 3
latest="".join(f'<article class="card post"><small>{html.escape(p["category"])}</small><h3><a href="blog/{p["slug"]}.html">{html.escape(p["title"])}</a></h3><p>{html.escape(p["excerpt"])}</p><a class="more" href="blog/{p["slug"]}.html">Read article →</a></article>' for p in posts[:3])
r=open(f'{R}/resources.html').read()
block=f'<!--latest-start--><div class="grid3">{latest}</div>\n    <p style="margin-top:28px"><a class="wl" href="blog.html">See all articles →</a></p><!--latest-end-->\n'
if '<!--latest-start-->' in r:
    r=re.sub(r'<!--latest-start-->.*?<!--latest-end-->\n',block,r,flags=re.S)
else:
    r=re.sub(r'<div class="grid3">(<article class="card post">.*?)</div>\n',block,r,count=1,flags=re.S)
r=r.replace('<h2>Latest insights</h2>','<h2>Latest from the blog</h2>')
open(f'{R}/resources.html','w').write(r)
print('built',len(posts))
