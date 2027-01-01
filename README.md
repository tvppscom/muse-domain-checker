# muse-domain-checker — 域名检查（Muse 技能）

> 🧰 免费在线工具箱：**[www.tvpps.com](https://www.tvpps.com)** —— 常用在线工具集合，打开即用。

给 Muse（或任何能跑 Python 的 AI Agent）用的极简域名检查工具，借鉴社区技能概念、自己重写，零依赖、只读、无需账号密钥：

- **DNS 记录**：A / AAAA / CNAME / MX / NS（公共 DNS-over-HTTPS 查询）
- **注册信息**：注册日期、到期日期、状态、注册商（公共 RDAP）
- **v1.1 新增**：直接显示还剩多少天到期，60 天内标红提醒续费

## 安装（Muse）

```bash
git clone https://github.com/tvppscom/muse-domain-checker.git ~/workspace/custom-skills/domain-checker
```

## 直接使用

```bash
python3 scripts/domaincheck.py example.com www.example.com [--json]
```

## 许可

MIT

---

🧰 更多免费在线工具：**[www.tvpps.com](https://www.tvpps.com)**

## 作者的其它项目

- 🖥️ 便宜 VPS 优惠文章：[blog.tvpps.com](https://blog.tvpps.com)（美国 VPS 分类）
- 💰 RackNerd 便宜 KVM VPS（年付 $21.99 起，续费同价）：[点击购买](https://my.racknerd.com/aff.php?aff=5534&pid=952)
  —— 这是作者的推广（AFF）链接：通过它购买，作者可能获得佣金，你的购买价格不变。不想用推广链接，可自行搜索 RackNerd 官网购买。

仓库地址：https://github.com/tvppscom/muse-domain-checker

## Muse 邀请码（新用户 48 小时内）

刚注册 Muse 的朋友注意：邀请码要在注册后 48 小时内兑换，入口是 Muse App「设置 > Redeem referral code」，或网页版「Settings > General > Usage > Redeem invite code」。

作者的邀请码：**`5UKIIR`**。披露：这是作者本人的邀请码，按 Muse 邀请页当前条款，兑换成功时双方都有词元奖励；奖励数和剩余名额以邀请页显示为准，填不了说明名额已用完或已过 48 小时。

New to Muse? Redeem an invite code within 48 hours of joining (App: Settings > Redeem referral code). My code: **`5UKIIR`** — disclosure: this is my own code, and under Muse's current invite terms both sides get bonus tokens when redemption succeeds.

## 2026-12-31 更新

- 支持网址输入，新增TXT/CAA/SOA、注册商名称、到期天数和DNSSEC状态。
- 新增离线自检：`python3 tests/test_offline.py`（不联网）。
