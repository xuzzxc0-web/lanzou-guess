import requests
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
s.get("https://www.123684.com/s/JceA-EhIi", timeout=20)
H={"Referer":"https://www.123684.com/s/JceA-EhIi"}
base="https://www.123684.com/api/share/get?"
for ob in ["file_name","fileName","FileId","1","0","time"]:
    for od in ["asc","desc","1","0"]:
        q=f"limit=100&next=0&orderBy={ob}&orderDirection={od}&shareKey=JceA-EhIi&ParentFileId=0&Page=1&event=homeListFile&operateType=&OrderId=&SharePwd=0000"
        r=s.get(base+q, timeout=20, headers=H)
        txt=r.text[:160].replace("\n"," ")
        print(ob, od, r.status_code, txt)
        if "订单" not in txt and "400" not in txt[:30]: pass
