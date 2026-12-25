import requests, time, collections
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
# tianyi success vs fail shapes
for ac in ["4avm","0000"]:
    r=s.get(f"https://cloud.189.cn/api/open/share/checkAccessCode.action?shareCode=uIZ3i2ZJV3Ev&accessCode={ac}", timeout=20,
            headers={"Referer":"https://cloud.189.cn/t/uIZ3i2ZJV3Ev"})
    print("TY", ac, r.status_code, "len", len(r.text), repr(r.text[:120]), "cookies", list(s.cookies.keys())[:4])
# rate limits
H123={"Referer":"https://www.123684.com/s/6gXfvd-7H9kh"}
s.get("https://www.123684.com/s/6gXfvd-7H9kh", timeout=20)
c=collections.Counter(); t0=time.time(); cap=None
for i in range(20):
    q=f"limit=100&next=0&orderBy=file_name&orderDirection=asc&shareKey=6gXfvd-7H9kh&ParentFileId=0&Page=1&event=homeListFile&operateType=&OrderId=&SharePwd={i:04d}"
    r=s.get("https://www.123684.com/api/share/get?"+q, timeout=20, headers=H123)
    j=r.json(); c[(j.get("code"), j.get("message"))]+=1
    if "验证" in r.text or "captcha" in r.text.lower(): cap=r.text[:150]
print("123 20 wrong %.1fs"%(time.time()-t0), dict(c), "captcha:", cap)
c=collections.Counter(); t0=time.time(); cap=None
for i in range(20):
    r=s.get(f"https://cloud.189.cn/api/open/share/checkAccessCode.action?shareCode=uIZ3i2ZJV3Ev&accessCode={i:04d}", timeout=20,
            headers={"Referer":"https://cloud.189.cn/t/uIZ3i2ZJV3Ev"})
    c[(r.status_code, "false" in r.text, len(r.text))]+=1
    if "验证" in r.text or "captcha" in r.text.lower(): cap=r.text[:150]
print("TY 20 wrong %.1fs"%(time.time()-t0), dict(c), "captcha:", cap)
