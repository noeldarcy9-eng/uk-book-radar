import json, datetime, urllib.parse, urllib.request, time
from pathlib import Path
queries = {'Fiction':'fiction novel','Motor Racing':'formula one motorsport racing','Movies':'cinema film history','Television':'television history','History':'british world history'}
books=[];seen=set()
for category,query in queries.items():
    params=urllib.parse.urlencode({'q':query,'sort':'new','limit':60,'fields':'key,title,author_name,first_publish_year,cover_i'})
    req=urllib.request.Request('https://openlibrary.org/search.json?'+params,headers={'User-Agent':'UKBookRadar/1.0 (personal catalogue discovery)'})
    try:
        with urllib.request.urlopen(req,timeout=30) as response: docs=json.load(response).get('docs',[])
    except Exception as exc:
        print(f'{category}: {exc}');continue
    for d in docs:
        key=d.get('key');year=d.get('first_publish_year')
        if not key or key in seen or not isinstance(year,int) or year<2024 or year>datetime.date.today().year+1:continue
        seen.add(key);books.append({'id':key,'category':category,'title':d.get('title','Untitled'),'author':', '.join(d.get('author_name',[])[:2]) or 'Unknown author','year':year,'cover':d.get('cover_i')})
    time.sleep(1)
path=Path(__file__).with_name('books.json')
if books:
    path.write_text(json.dumps({'updated':datetime.date.today().isoformat(),'books':books},ensure_ascii=False,indent=2)+'\n')
else:
    print('No results; retaining existing catalogue')
