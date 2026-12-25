import requests, re, json
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
s.get("https://www.123684.com/s/JceA-EhIi", timeout=20)
q = "limit=100&next=0&orderBy=&orderDirection=&shareKey=JceA-EhIi&ParentFileId=&Page=1&event=HomeRequest&operateType=&OrderId=&SharePwd=0000"
for base in ["https://www.123684.com/api/share/get?","https://www.123684.com/share/get?","https://www.123pan.com/api/share/get?","https://api.123pan.com/api/share/get?"]:
    try:
        r = s.get(base+q, timeout=20, headers={"Referer":"https://www.123684.com/s/JceA-EhIi"})
        print(base, r.status_code, r.text[:200].replace("\n"," "))
    except Exception as e:
        print(base, "ERR", e)
