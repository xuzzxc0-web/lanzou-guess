#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""通过 Clash 的命名管道 API 读/切换出口节点。

管道名: \\\\.\\pipe\\verge-mihomo-production-<hash>
用法:
  python clash_pipe.py list          看 出口 组当前选中谁 / 可选项
  python clash_pipe.py set <节点名>   把 出口 组切到该节点
  python clash_pipe.py ip            看当前出口 IP
"""
import json
import os
import sys
import time

import requests

PIPE_NAME = None


def find_pipe():
    global PIPE_NAME
    if PIPE_NAME:
        return PIPE_NAME
    import glob
    cands = glob.glob(r"\\.\pipe\verge-mihomo-production-*")
    if not cands:
        raise SystemExit("找不到 Clash 的 verge-mihomo-production pipe")
    PIPE_NAME = cands[0]
    return PIPE_NAME


def http(method: str, path: str, body: dict | None = None, timeout=15):
    # 设了 CLASH_API (如 http://127.0.0.1:9090) 就走普通 HTTP, 给 VPS/Linux 用
    base = os.environ.get("CLASH_API")
    if base:
        r = requests.request(method, base.rstrip("/") + path, json=body, timeout=timeout,
                             headers={"Authorization": "Bearer " + os.environ.get("CLASH_SECRET", "")})
        return f"HTTP/1.1 {r.status_code} {r.reason}", r.text
    pipe = find_pipe()
    content = json.dumps(body).encode() if body is not None else b""
    head = f"{method} {path} HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n"
    if body is not None:
        head += "Content-Type: application/json\r\nContent-Length: %d\r\n" % len(content)
    head += "\r\n"
    req = head.encode() + content
    with open(pipe, "r+b", buffering=0) as f:
        f.write(req)
        chunks = []
        while True:
            b = f.read(65536)
            if not b:
                break
            chunks.append(b)
    raw = b"".join(chunks)
    if b"Transfer-Encoding: chunked" in raw.split(b"\r\n\r\n", 1)[0] or b"transfer-encoding: chunked" in raw.split(b"\r\n\r\n", 1)[0].lower():
        body_bytes = raw.split(b"\r\n\r\n", 1)[1]
        out, rest = [], body_bytes
        while True:
            nl = rest.find(b"\r\n")
            if nl < 0:
                break
            try:
                n = int(rest[:nl].split(b";")[0], 16)
            except Exception:
                break
            rest = rest[nl + 2:]
            if n == 0:
                break
            out.append(rest[:n])
            rest = rest[n + 2:]
        raw = b"\r\n\r\n".join([raw.split(b"\r\n\r\n", 1)[0], b"".join(out)])
    head, _, payload = raw.partition(b"\r\n\r\n")
    return head.decode("utf-8", "replace").split("\r\n")[0], payload.decode("utf-8", "replace")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    mode = sys.argv[1] if len(sys.argv) > 1 else "list"
    if mode == "list":
        st, txt = http("GET", "/proxies")
        data = json.loads(txt)["proxies"]
        for g in ("出口", "住宅入口", "机场", "优选"):
            if g in data:
                p = data[g]
                print(f"[{g}] type={p.get('type')} now={p.get('now')} "
                      f"n={len(p.get('all', []))}")
        # 匹配到 出口 组时, 看看它实际选的节点
        g = data.get("出口", {})
        print("出口 all[:20] =", g.get("all", [])[:20])
    elif mode == "set":
        name = sys.argv[2]
        st, txt = http("PUT", "/proxies/%E5%87%BA%E5%8F%A3", {"name": name})
        print(st, txt[:200])
    elif mode == "ip":
        print(requests.get("https://api.ipify.org", timeout=15).text)
    else:
        print("未知模式")


if __name__ == "__main__":
    main()
