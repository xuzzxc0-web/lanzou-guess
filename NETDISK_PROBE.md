# 其他网盘提取码校验接口实测

测试时间：2026-12-26；环境：本机单出口 IP（CLI 请求，普通浏览器 UA）；每个网盘用公开分享链接「正确提取码 / 错码 0000」各测一次，再连发 20 个错码看有没有验证码或限流。
脚本都在 `probes/` 目录，可直接 `python probes/xxx.py` 复现。

| 网盘 | 校验接口 | 正确返回 | 错码返回 | 连续 20 次错码 | 能不能自动跑 |
|---|---|---|---|---|---|
| 夸克 | `POST https://drive-pc.quark.cn/1/clouddrive/share/sharepage/token?pr=ucpro&fr=pc`，JSON `{"pwd_id":"<分享id>","passcode":"<提取码>"}` | `{"status":200,"code":0,"data":{"stoken":...}}` | `{"status":404,"code":41007,"message":"提取码错误"}` | 1.5 秒，20 次全是 41007，无验证码 | **能**（20 次/1.5s，无限流） |
| 百度 | 先 GET `https://pan.baidu.com/share/init?surl=<surl>` 拿 BAIDUID，再 `POST https://pan.baidu.com/share/verify?surl=<surl>&t=<毫秒>&channel=chunlei&web=1&app_id=250528&clienttype=0`，表单 `pwd=<码>&vcode=&vcode_str=` | `{"errno":0,"randsk":"..."}` | `{"errno":-9,"err_msg":""}` | 3.4 秒，20 次全是 -9，无验证码 | **能**，但百度风控更强，长时间跑会弹图形验证码（errno -62），见 `src/baidu_brute.py` 的 `--on-vcode` |
| 123 云盘 | `GET https://www.123684.com/api/share/get?limit=100&next=0&orderBy=file_name&orderDirection=asc&shareKey=<key>&ParentFileId=0&Page=1&event=homeListFile&operateType=&OrderId=&SharePwd=<码>`（`shareKey` 即 `/s/xxx-yyy` 里 `xxx-yyy`） | `{"code":0,"message":"ok","data":{...}}` | `{"code":5103,"message":"提取码错误"}` | 2.0 秒，20 次全是 5103，无验证码 | **能** |
| 阿里云盘 | `POST https://api.alipan.com/v2/share_link/get_share_token`，JSON `{"share_id":"<id>","share_pwd":"<码>"}` | `200`，返回 `share_token`（2 小时有效） | `400 {"code":"InvalidResource.SharePwd"}` | 前 2 次 400，第 3 次起 `429 TooManyRequests` | **很难**：每个 IP 只给 2 次机会，必须靠大量出口 IP 或长时间等 |
| 天翼云盘 | `GET https://cloud.189.cn/api/open/share/checkAccessCode.action?shareCode=<码>&accessCode=<提取码>` | `200` 且响应体为空 | `200`，XML `<successResp><success>false</success></successResp>` | 第 4 次起 `400 <code>ShareAccessCodeFaildCountOver</code>`，之后一直报这个 | **不行**：错几次就把这个分享锁了 |
| 迅雷云盘 | 页面走 RPC 风格 `share/getShare`，底层 `api-pan.xunlei.com`，带 `pass_code_token`、`withCaptcha` | 未能验证 | 未能验证 | 直接请求返回 `device_id is empty`，需要网页端设备参数 | **待验证** |

## 各网盘的接入要点

- **夸克**：分享页本身是前端渲染，直接调 token 接口即可；无提取码的分享传空 `passcode` 也返回 200。
- **百度**：`surl` 是链接 `/s/1XXXX` 里去掉开头的 `1`；必须先访问一次分享页把 `BAIDUID` cookie 带上；成功后把 `randsk` URL 编码写进 `BDCLND` cookie 即可访问文件。
- **123 云盘**：域名用 `www.123684.com`；`www.123pan.com/s/...` 会 404。参数缺 `ParentFileId`、`orderBy`、`orderDirection` 时报 400 并提示缺哪个。
- **阿里云盘**：`api.alipan.com` 与 `api.aliyundrive.com` 都可以。
- **天翼云盘**：成功判别看「200 且响应体为空」；错误 XML 的 `<success>false</success>`。
- **迅雷云盘**：分享页下发的 JS 里可以看到 `pass_code`、`pass_code_token`、`withCaptcha` 等字段，接口需要携带设备标识，尚未跑通。

## 用到的样本链接（公开搜索结果）

- 夸克：`https://pan.quark.cn/s/50f95054d569?pwd=gdaa`（提取码 gdaa）
- 百度：`https://pan.baidu.com/s/1yCCeNMb0FNCJKDIE6EASYA`（提取码 lrp3）
- 123 云盘：`https://www.123684.com/s/6gXfvd-7H9kh`（提取码 Pbdl）
- 阿里云盘：`https://www.alipan.com/s/jQ7EJPwYgKF`（提取码 97sp）
- 天翼云盘：`https://cloud.189.cn/t/uIZ3i2ZJV3Ev`（访问码 4avm）
- 迅雷云盘：`https://pan.xunlei.com/s/VOSZezeJCYesCKKKrGNJWRhkA1`（提取码 bhgu）
