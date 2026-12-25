import requests
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
s.get("https://www.123684.com/s/JceA-EhIi", timeout=20)
H={"Referer":"https://www.123684.com/s/JceA-EhIi"}
for pf in ["0","-1"]:
    for pwd in ["", "0000"]:
        q=f"limit=100&next=0&orderBy=&orderDirection=&shareKey=JceA-EhIi&ParentFileId={pf}&Page=1&event=HomeRequest&operateType=&OrderId=&SharePwd={pwd}"
        r = s.get("https://www.123684.com/api/share/get?"+q, timeout=20, headers=H)
        print(pf, repr(pwd), r.status_code, r.text[:220].replace("\n"," "))
