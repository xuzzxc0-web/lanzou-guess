import requests
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
links = [("jQ7EJPwYgKF","97sp"),("dEJkvoDCd9c","sqc1"),("Tz5EAEHDcPg","m04f"),("nKrpMyS8SwA","61yx")]
for sid, pwd in links:
    for p in [pwd, "0000"]:
        r=s.post("https://api.alipan.com/v2/share_link/get_share_token", json={"share_id":sid,"share_pwd":p}, timeout=20,
                 headers={"Referer":"https://www.alipan.com/","Origin":"https://www.alipan.com"})
        print("ALI", sid, p, r.status_code, r.text[:150].replace("\n"," "))
