import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
r = s.get("https://statics.123pan.com/assets/js/index.ad0398f1.js", timeout=30)
t = r.text
print("js len", len(t), r.status_code)
eps = sorted(set(re.findall(r'["\'](/[a-zA-Z0-9_/\-\.]*(?:share|verify|pwd|passcode|info)[a-zA-Z0-9_/\-\.]*)["\']', t)))
print("eps:", eps[:40])
for kw in ["share/info","verify","passcode","shareKey","getShareInfo","shareInfo"]:
    idx = t.find(kw)
    print(kw, idx, t[max(0,idx-80):idx+120].replace("\n"," ")[:200] if idx>=0 else "")
