import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
for u in ["https://static-pan.xunlei.com/prod/2b8060eb-1670666/pages/s/_id/index.83b1d7666a6af305a8f1.js",
          "https://static-pan.xunlei.com/prod/2b8060eb-1670666/utils-async.a907f00ca11d6c7d5720.js"]:
    try:
        t = s.get(u, timeout=30).text
    except Exception as e:
        print("ERR", e); continue
    print("==", u.split("/")[-1], len(t))
    for kw in ["/share/","share_id","pass_code"]:
        idxs=[m.start() for m in re.finditer(re.escape(kw), t)][:5]
        for i in idxs:
            print("  ",kw,"|", t[max(0,i-90):i+110].replace("\n"," ")[:200])
