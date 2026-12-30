#!/usr/bin/env python3
"""domain-checker: DNS + registration expiry, no account/key.
By tvppscom - free online toolbox: www.tvpps.com
Standard library only, read-only. Uses Cloudflare DNS-over-HTTPS and RDAP.
Usage: domaincheck.py <domain-or-url> [more...] [--json]
"""
import argparse, json, re, sys, urllib.parse, urllib.request
from datetime import datetime, timezone

UA = "domain-checker/1.2 (personal read-only tool)"
RECORDS = ("A", "AAAA", "CNAME", "MX", "NS", "TXT", "CAA", "SOA")

def normalize_domain(value):
    value = value.strip().lower()
    if "://" in value:
        value = urllib.parse.urlparse(value).hostname or value
    else:
        value = value.split("/")[0].split(":")[0].strip(".")
    return value.encode("idna").decode("ascii") if value else value

def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

def dns(domain, typ):
    try:
        d = get_json("https://cloudflare-dns.com/dns-query?" + urllib.parse.urlencode({"name": domain, "type": typ}))
        return {"records": [a.get("data", "") for a in d.get("Answer", [])], "status": d.get("Status")}
    except Exception as e:
        return {"records": [], "error": str(e)}

def registrar_name(entity):
    try:
        for row in entity.get("vcardArray", [None, []])[1]:
            if row and row[0] == "fn" and len(row) > 3:
                return row[3]
    except Exception:
        pass
    return entity.get("handle")

def check(value):
    domain = normalize_domain(value)
    r = {"input": value, "domain": domain, "checked_at": datetime.now(timezone.utc).isoformat()}
    r["dns_errors"] = {}
    for t in RECORDS:
        result = dns(domain, t)
        r[t] = result["records"]
        if result.get("error"):
            r["dns_errors"][t] = result["error"]
    try:
        rd = get_json(f"https://rdap.org/domain/{urllib.parse.quote(domain)}")
        events = {e.get("eventAction"): e.get("eventDate") for e in rd.get("events", [])}
        exp = events.get("expiration")
        days = None
        if exp:
            days = (datetime.fromisoformat(exp.replace("Z", "+00:00")) - datetime.now(timezone.utc)).days
        r["rdap"] = {
            "status": rd.get("status"), "events": events, "expires": exp,
            "days_left": days,
            "registrar": [registrar_name(e) for e in rd.get("entities", []) if "registrar" in e.get("roles", [])],
            "nameservers": [n.get("ldhName") for n in rd.get("nameservers", [])],
            "dnssec_signed": (rd.get("secureDNS") or {}).get("delegationSigned"),
        }
    except Exception as e:
        r["rdap"] = {"error": str(e), "note": "subdomains usually have no RDAP record"}
    return r

def show(r):
    print(f"== {r['domain']} ==")
    for t in RECORDS:
        if r.get(t):
            print(f"{t}: {', '.join(r[t][:8])}")
    rd = r.get("rdap") or {}
    if rd.get("expires"):
        warn = "  <-- RENEW SOON" if (rd.get("days_left") or 999) < 60 else ""
        print(f"expires: {rd['expires'][:10]} ({rd.get('days_left')} days left){warn}")
    if rd.get("registrar"): print("registrar:", ", ".join(str(x) for x in rd["registrar"] if x))
    print("rdap status:", rd.get("status") or rd.get("error"))
    if rd.get("dnssec_signed") is not None: print("dnssec signed:", rd["dnssec_signed"])

def main(argv=None):
    p = argparse.ArgumentParser(description="Check DNS records and domain expiry via public DoH/RDAP.")
    p.add_argument("domains", nargs="+")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    results = [check(d) for d in args.domains]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results: show(r); print()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
