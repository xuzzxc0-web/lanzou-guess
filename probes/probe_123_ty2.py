import requests
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
# ---- 123pan with fresh link
s.get("https://www.123684.com/s/6gXfvd-7H9kh", timeout=20)
H={"Referer":"https://www.123684.com/s/6gXfvd-7H9kh"}
for pwd in ["Pbdl","0000"]:
    q=f"limit=100&next=0&orderBy=file_name&orderDirection=asc&shareKey=6gXfvd-7H9kh&ParentFileId=0&Page=1&event=homeListFile&operateType=&OrderId=&SharePwd={pwd}"
    r=s.get("https://www.123684.com/api/share/get?"+q, timeout=20, headers=H)
    print("123", pwd, r.status_code, r.text[:260].replace("\n"," "))
# ---- tianyi
for code in ["VZFn2uZbUvu2","uIZ3i2ZJV3Ev","YZRfuuAnaeQz"]:
    for ac in ["0000","nfo2","4avm",""]:
        for api in [f"https://cloud.189.cn/api/open/share/checkAccessCode.action?shareCode={code}&accessCode={ac}",
                    f"https://cloud.189.cn/api/open/share/getShareInfoByCodeV2.action?shareCode={code}&accessCode={ac}"]:
            try:
                r=s.get(api, timeout=20, headers={"Referer":f"https://cloud.189.cn/t/{code}"})
                print("TY", code, repr(ac), api.split('/')[-1][:45], r.status_code, r.text[:160].replace("\n"," "))
            except Exception as e:
                print("TY ERR", e)
