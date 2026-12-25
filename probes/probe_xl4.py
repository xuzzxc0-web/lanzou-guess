import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
urls = ["https://static-pan.xunlei.com/prod/2b8060eb-1670666/commons/app.dd4890f70cfc4269eef2.js",
        "https://static-pan.xunlei.com/prod/2b8060eb-1670666/105.f7d05ed9ad0d1203f710.js",
        "https://static-pan.xunlei.com/prod/2b8060eb-1670666/utils-initial.e8c4154e80ac01f0c36e.js"]
for u in urls:
    t = s.get(u, timeout=30).text
    print("==", u.split("/")[-1], len(t))
    for pat in [r'/drive/v1/share[a-zA-Z0-9_/\-]*', r'share/[a-z_]+', r'pass_code[a-z_]*']:
        found = sorted(set(re.findall(pat, t)))[:20]
        print("  ", pat, found[:15])
