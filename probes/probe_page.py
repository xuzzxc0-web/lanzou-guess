import requests, re
UA = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}
urls = {
 "quark": "https://pan.quark.cn/s/bd13cb53c72a",
 "baidu": "https://pan.baidu.com/s/1yCCeNMb0FNCJKDIE6EASYA",
 "p123": "https://www.123pan.com/s/JceA-KQwi.html",
 "tianyi": "https://cloud.189.cn/t/YZRfuuAnaeQz",
}
for k,u in urls.items():
    try:
        r = requests.get(u, headers=UA, timeout=20, allow_redirects=True)
        t = r.text
        kw = [w for w in ["请输入提取码","提取码","访问码","passcode","pwd","password"] if w in t]
        print(k, r.status_code, len(t), "url:", r.url[:80], "kw:", kw[:5])
        print("   title:", (re.search(r'<title>(.*?)</title>', t, re.S) or [None,""] )[1][:60].strip())
    except Exception as e:
        print(k, "ERR", e)
