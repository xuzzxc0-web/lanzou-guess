import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
r=s.get("https://pan.xunlei.com/s/VOSZezeJCYesCKKKrGNJWRhkA1", timeout=20)
t=r.text
for kw in ["pass_code","share_password","passCode","password","sharePwd","pwd"]:
    idxs=[m.start() for m in re.finditer(kw, t)][:3]
    for i in idxs: print(kw,"|", t[max(0,i-100):i+120].replace("\n"," ")[:220])
js = re.findall(r'src="([^"]+\.js[^"]*)"', t)
print("js count", len(js), js[:8])
