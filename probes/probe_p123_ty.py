import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
for k,u in {"123a":"https://www.123pan.com/s/JceA-EhIi","123b":"https://www.123pan.com/s/JceA-8hai","123c":"https://www.123684.com/s/JceA-EhIi"}.items():
    r = s.get(u, timeout=20)
    print(k, r.status_code, len(r.text), r.url[:90])
    if r.status_code==200:
        for kw in ["提取码","shareKey","share_key","passcode","pwd"]:
            if kw in r.text: print("   kw:", kw, "ctx:", r.text[r.text.find(kw)-40:r.text.find(kw)+60].replace("\n"," ")[:120])
r = s.get("https://cloud.189.cn/t/YZRfuuAnaeQz", timeout=20)
print("tianyi", r.status_code, len(r.text))
for kw in ["accessCode","shareCode","shareId","访问码","提取码","share/share"]:
    i = r.text.find(kw)
    if i>=0: print("   kw:", kw, "|", r.text[max(0,i-80):i+120].replace("\n"," ")[:200])
