import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
t = s.get("https://statics.123pan.com/assets/js/index.ad0398f1.js", timeout=30).text
for m in re.finditer(r'verify', t):
    i=m.start(); print("|", t[max(0,i-160):i+160].replace("\n"," ")[:330])
