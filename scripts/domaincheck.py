#!/usr/bin/env python3
"""domain-checker: DNS + expiry basics for a domain, no account/key.
By tvppscom - free online toolbox: www.tvpps.com
Standard library only, read-only. Uses public DNS-over-HTTPS (Cloudflare)
and RDAP. Usage: domaincheck.py <domain> [domain...] [--json]"""
import json, re, sys, urllib.request, urllib.parse
UA = "domain-checker/1.1 (personal read-only tool)"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/dns-json"})
    return json.loads(urllib.request.urlopen(req, timeout=15).read())

def dns(domain, typ):
    try:
        d = get(f"https://cloudflare-dns.com/dns-query?name={urllib.parse.quote(domain)}&type={typ}")
        return [a["data"] for a in d.get("Answer", [])]
    except Exception as e:
        return [f"error: {e}"]

def check(domain):
    domain = re.sub(r"^https?://", "", domain).strip("/")
    r = {"domain": domain}
    for t in ("A", "AAAA", "CNAME", "MX", "NS", "TXT"):
        r[t] = dns(domain, t)
    try:
        rd = get(f"https://rdap.org/domain/{urllib.parse.quote(domain)}")
        r["rdap"] = {"status": rd.get("status"),
                     "events": {e["eventAction"]: e["eventDate"] for e in rd.get("events", [])},
                     "registrar": [e.get("vcardArray", [None, []])[1] for e in rd.get("entities", [])
                                   if "registrar" in e.get("roles", [])]}
    except Exception as e:
        r["rdap"] = {"error": str(e)}
    return r

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--json"]
    if not args: print(__doc__); sys.exit(2)
    results = [check(d) for d in args]
    if "--json" in sys.argv: print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            print(f"== {r['domain']} ==")
            for t in ("A", "AAAA", "CNAME", "MX", "NS"):
                if r[t]: print(f"{t}: {', '.join(r[t][:6])}")
            exp = (r["rdap"].get("events") or {}).get("expiration")
            if exp:
                from datetime import datetime, timezone
                days = (datetime.fromisoformat(exp.replace("Z","+00:00")) - datetime.now(timezone.utc)).days
                print(f"expires: {exp[:10]} ({days} days left)" + ("  <-- RENEW SOON" if days < 60 else ""))
            print("rdap status:", r["rdap"].get("status"))
