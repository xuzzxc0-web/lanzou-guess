import requests, json, time
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
surl="yCCeNMb0FNCJKDIE6EASYA"
r0 = s.get(f"https://pan.baidu.com/share/init?surl={surl}", timeout=20)
for pwd in ["lrp3","0000","1234","zzzz"]:
    t=int(time.time()*1000)
    r = s.post(f"https://pan.baidu.com/share/verify?surl={surl}&t={t}&channel=chunlei&web=1&app_id=250528&clienttype=0",
               data={"pwd":pwd,"vcode":"","vcode_str":""}, timeout=20,
               headers={"Referer": r0.url, "X-Requested-With":"XMLHttpRequest"})
    print("baidu", pwd, r.status_code, r.text[:160].replace("\n"," "))
# quark with passcode link
for pid, pwd in [("50f95054d569","gdaa"), ("50f95054d569","0000")]:
    r = s.post("https://drive-pc.quark.cn/1/clouddrive/share/sharepage/token?pr=ucpro&fr=pc",
               json={"pwd_id":pid,"passcode":pwd}, timeout=20,
               headers={"Referer":"https://pan.quark.cn/","Origin":"https://pan.quark.cn"})
    print("quark", pid, pwd, r.status_code, r.text[:200])
