import requests, json, time, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)

# ---- baidu
r0 = s.get("https://pan.baidu.com/share/init?surl=yCCeNMb0FNCJKDIE6EASYA", timeout=20)
print("baidu page", r0.status_code, len(r0.text), "cookies:", list(s.cookies.keys())[:6])
surl = "yCCeNMb0FNCJKDIE6EASYA"
t = int(time.time()*1000)
r = s.post(f"https://pan.baidu.com/share/verify?surl={surl}&t={t}&channel=chunlei&web=1&app_id=250528&clienttype=0",
           data={"pwd":"0000","vcode":"","vcode_str":""}, timeout=20,
           headers={"Referer": r0.url, "X-Requested-With":"XMLHttpRequest"})
print("baidu verify:", r.status_code, r.text[:300])

# ---- quark
r2 = s.post("https://drive-pc.quark.cn/1/clouddrive/share/sharepage/token?pr=ucpro&fr=pc",
            json={"pwd_id":"bd13cb53c72a","passcode":"0000"}, timeout=20,
            headers={"Referer":"https://pan.quark.cn/","Origin":"https://pan.quark.cn"})
print("quark token:", r2.status_code, r2.text[:300])
r3 = s.post("https://drive-pc.quark.cn/1/clouddrive/share/sharepage/token?pr=ucpro&fr=pc",
            json={"pwd_id":"bd13cb53c72a","passcode":""}, timeout=20,
            headers={"Referer":"https://pan.quark.cn/","Origin":"https://pan.quark.cn"})
print("quark nopwd:", r3.status_code, r3.text[:300])
