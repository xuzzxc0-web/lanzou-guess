# lanzou-guess

蓝奏云分享链接「提取码」的自动化猜测工具，附带出口轮换脚本和其他网盘的接口实测脚本。

> 仅用于对自己有权访问的分享链接做提取码找回 / 安全自测。

## 组成

| 文件 | 作用 |
|---|---|
| `src/lanzou_brute.py` | 单链接提取码猜测：自动过 acw_sc__v2 盾、取 ajax + sign、多线程、全局限速、断点续跑、遇风控自动退避 |
| `src/lanzou_rot.py` | 配合 Clash Verge / mihomo 的出口轮换器：按组批量刷新延迟测速 → 切换节点；多个 worker 各自绑定一个出口并按 `--node-quota` 自动换节点 |
| `src/clash_pipe.py` | 读写 Clash API：Linux/macOS 走 `CLASH_API` HTTP，Windows 走命名管道 `\\.\pipe\verge-mihomo-production-*` |
| `src/baidu_brute.py` | 百度网盘同功能脚本：`/share/verify` + 图形验证码应答策略（人工/外接识别/换出口） |
| `probes/` | 各网盘提取码校验接口的实测脚本（见 `NETDISK_PROBE.md`） |

## 快速开始

```bash
# 4 位 字母+数字
python src/lanzou_brute.py --url "https://wwapu.lanzn.com/iCO0c4hdk28f" ^
    --preset alnum --length 4 --threads 16 --rps 30

# 断点续跑（--start 跳过前 N 个候选）
python src/lanzou_brute.py --url "..." --preset alnum --length-min 4 --length 6 ^
    --progressive --threads 64 --rps 150 --start 123456 --log run.log
```

常用参数：

- `--preset {alnum,digits,full,lower}` / `--charset` / `--wordlist`：候选空间（`alnum`=a–z0–9，`digits`=0–9，`full`=a–z0–9，`lower`=a–z）
- `--length` / `--length-min` / `--progressive` / `--upper`
- `--threads`、`--rps`（全局每秒上限）、`--delay`、`--timeout`
- `--proxy-file`：出口池，一行一个 `http://user:pass@host:port`
- `--lock-sleep`：遇风控后的退避基数（秒，逐次翻倍）
- `--start` / `--refresh-every` / `--sign-ttl` / `--min-refresh-gap`：续跑与签名刷新
- `--multi-endpoint` / `--endpoint-cooldown` / `--per-endpoint-rps`：多取页端点分流
- `--checkpoint`、`--log`、`--verbose`、`--stagger`

`lanzou_rot.py` 额外参数：`--groups`、`--ports`、`--via-listener`、`--workers`、`--node-quota`、`--no-restore`、`--node-ptr`、`--direct-proxy`。
Windows 上运行前设置环境变量 `CLASH_API`（HTTP 方式）或使用默认命名管道。

## 判定逻辑（实测）

- 校验页 `POST {ajax}`，表单 `action=downprocess&sign=...&kd=1&p=<提取码>`
- 正确：响应 `zt=1`；错误：`zt=0, inf=密码错误`；被风控：HTTP 409（出口 IP 被限流，换出口即可）
- `sign` 有效期约 120–180 秒，脚本按 `--sign-ttl` 自动重取分享页

## 打包 exe

```bash
pip install pyinstaller requests
pyinstaller --onefile --console --name lanzou_brute src/lanzou_brute.py
pyinstaller --onefile --console --name lanzou_rot  src/lanzou_rot.py
```

## 联系

有问题加 QQ：**2114003705**

## 其他网盘

见 [NETDISK_PROBE.md](NETDISK_PROBE.md)：夸克、百度、123 云盘、阿里云盘的校验接口都能直接判对错；天翼云盘 4 次错码后锁死分享；迅雷云盘接口需要设备参数，未完成。
