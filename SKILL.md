---
name: domain-checker
description: Check a domain's DNS records and registration/expiry via public DoH and RDAP, no account or key, with Muse's own read-only script. Use for domain expiry checks, DNS diagnosis, or verifying where a subdomain points.
---

# domain-checker — 域名检查

由 tvppscom 发布（免费在线工具箱 www.tvpps.com）。Python 标准库、零依赖、只读。

```bash
python3 ~/workspace/custom-skills/domain-checker/scripts/domaincheck.py <域名> [域名...] [--json]
```

输出 A/AAAA/CNAME/MX/NS 记录与注册、到期日期。子域名查不到 RDAP 属正常（只有主域名有）。
