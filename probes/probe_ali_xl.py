import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
# ---- ali
for sid, pwd in [("xSueYTf1w5f","9sq2"), ("xSueYTf1w5f","0000")]:
    for host in ["https://api.alipan.com","https://api.aliyundrive.com"]:
        try:
            r=s.post(host+"/v2/share_link/get_share_token", json={"share_id":sid,"share_pwd":pwd}, timeout=20,
                     headers={"Referer":"https://www.alipan.com/","Origin":"https://www.alipan.com"})
            print("ALI", pwd, host.split("//")[1], r.status_code, r.text[:220].replace("\n"," "))
        except Exception as e: print("ALI ERR", e)
# ---- xunlei page
r=s.get("https://pan.xunlei.com/s/VOSZezeJCYesCKKKrGNJWRhkA1", timeout=20)
print("XL page", r.status_code, len(r.text), r.url[:100])
print("title:", (re.search(r'<title>(.*?)</title>', r.text, re.S) or ["",""])[1][:60])
for kw in ["pass_code","share_id","提取码","api-pan"]:
    i=r.text.find(kw)
    if i>=0: print("  kw",kw,"|", r.text[max(0,i-80):i+100].replace("\n"," ")[:200])
