import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
t = s.get("https://statics.123pan.com/assets/js/index.ad0398f1.js", timeout=30).text
for kw in ["提取码","goapi/v1/share/","share/pwd","SharePwd","sharePwd","/share/info","share/verify"]:
    idxs=[m.start() for m in re.finditer(re.escape(kw), t)]
    print("==",kw,len(idxs))
    for i in idxs[:4]:
        print("   |", t[max(0,i-120):i+160].replace("\n"," ")[:280])
