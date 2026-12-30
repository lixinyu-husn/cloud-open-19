import json,urllib.request,urllib.parse,re,html
h={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","Accept-Language":"zh-CN,zh;q=0.9,en;q=0.8"}
u="https://api.bilibili.com/x/web-interface/ranking/v2?rid=0&type=all"
items=[]; err=""
try:
    req=urllib.request.Request(u,headers=h)
    b=urllib.request.urlopen(req,timeout=60).read()
    try: t=b.decode("utf-8")
    except: t=b.decode("latin-1","ignore")
    try: J=json.loads(t)
    except: J={}
    for a in J['data']['list']:
      items.append({'id':str(a.get('bvid')),'title':a.get('title'),'author':(a.get('owner') or {}).get('name'),'summary':str(a.get('desc') or '')[:200],'url':'https://www.bilibili.com/video/'+str(a.get('bvid')),'metrics':{'view':a.get('stat',{}).get('view')}})
except Exception as e:
    err=str(e)[:180]
seen=set(); out=[]
for x in items:
    if not isinstance(x,dict): continue
    k=str(x.get("id") or x.get("title") or "")
    if not k or k in seen: continue
    seen.add(k); out.append(x)
json.dump({"lane":33,"domain":"web_bilibili","category":"web","url":u,"count":len(out),"error":err if not out else "","items":out[:6000]},open("BLINDSPOT_SHARD.json","w"),ensure_ascii=False)
