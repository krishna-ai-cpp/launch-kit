from pathlib import Path
import json,sys,subprocess,urllib.parse,urllib.request
q=' '.join(sys.argv[1:]).strip() or 'supabase'
root=Path(__file__).resolve().parent
try:
 r=subprocess.run([root/'node_modules/.bin/api-anything','call','hacker-news','search','query='+q,'--fields','title,url','--max-tier','1'],capture_output=True,timeout=18,check=True)
 rows=json.loads(r.stdout)
 if isinstance(rows,dict): rows=rows.get('hits',rows.get('data',[]))
 if not isinstance(rows,list) or not rows or not isinstance(rows[0],dict) or 'title' not in rows[0]: raise ValueError()
 source='API Anything'
except (ValueError,subprocess.SubprocessError):
 with urllib.request.urlopen('https://hn.algolia.com/api/v1/search?tags=story&query='+urllib.parse.quote(q),timeout=12) as r: rows=json.load(r)['hits']
 source='HN search API'
seen=set()
out=[]
for a in rows:
 url=a.get('url') or ''
 if url.startswith('https://') and url not in seen and a.get('title'):
  seen.add(url)
  out.append(dict(title=a['title'][:300],url=url))
 if len(out)==5:break
if not out:sys.exit('No HTTPS results')
(root/'latest.json').write_text(json.dumps(out,indent=2))
print(source,len(out),'candidates in latest.json')
