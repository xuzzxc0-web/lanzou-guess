import requests
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
for i in range(6):
    r=s.get(f"https://cloud.189.cn/api/open/share/checkAccessCode.action?shareCode=uIZ3i2ZJV3Ev&accessCode={i:04d}", timeout=20,
            headers={"Referer":"https://cloud.189.cn/t/uIZ3i2ZJV3Ev"})
    print(i, r.status_code, r.text[:200].replace("\n"," "))
