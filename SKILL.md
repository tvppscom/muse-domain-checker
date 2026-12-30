---
name: domain-checker
description: 查域名 DNS 记录、注册商、到期天数和 DNSSEC 状态，无账号无密钥。域名续费、DNS 诊断、确认子域名指向时使用。
---

# domain-checker — 域名检查

由 tvppscom 发布（免费在线工具箱 www.tvpps.com）。Python 标准库、零依赖、只读，使用公开 DoH 与 RDAP。

```bash
python3 ~/workspace/custom-skills/domain-checker/scripts/domaincheck.py <域名或网址> [更多...] [--json]
```

输出 A/AAAA/CNAME/MX/NS/TXT/CAA/SOA、注册商、状态、到期日期与剩余天数、DNSSEC 是否签名。网址会自动提取域名；子域名查不到 RDAP 属正常，只有主域名有注册记录。
