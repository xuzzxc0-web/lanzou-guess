import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
r = s.get("https://www.123684.com/s/JceA-EhIi", timeout=20)
t = r.text
print("len", len(t), "status", r.status_code)
for m in re.finditer(r'(?:api|share|verify|pwd|pass)[A-Za-z0-9_/\-\.]{0,60}', t):
    pass
paths = sorted(set(re.findall(r'["\'](/[A-Za-z0-9_\-/\.]{3,80})["\']', t)))
print("paths:", paths[:60])
for kw in ["verify","shareKey","passcode","pwd","getShare","CheckShare","share/info"]:
    for m in re.finditer(kw, t):
        i=m.start(); print(kw, "|", t[max(0,i-60):i+90].replace("\n"," ")[:160]); break
scripts = re.findall(r'src=["\']([^"\']+\.js[^"\']*)["\']', t)
print("scripts:", scripts[:20])
