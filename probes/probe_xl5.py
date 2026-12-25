import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
t = s.get("https://static-pan.xunlei.com/prod/2b8060eb-1670666/105.f7d05ed9ad0d1203f710.js", timeout=30).text
for m in re.finditer("pass_code", t):
    i=m.start(); print("|", t[max(0,i-140):i+140].replace("\n"," ")[:280])
