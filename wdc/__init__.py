"""Python client for the WHOIS Data Center /v4 API (standard library only)."""
import json, os, urllib.error, urllib.parse, urllib.request

__all__ = ["Client", "WDCError"]
BASE = "https://api.whoisdatacenter.com/v4"


class WDCError(Exception):
    def __init__(self, status, message):
        super().__init__(f"HTTP {status}: {message}")
        self.status = status


class Client:
    def __init__(self, api_key=None, timeout=120):
        self.api_key = api_key or os.environ.get("WDC_API_KEY")
        if not self.api_key:
            raise ValueError("Pass api_key or set WDC_API_KEY")
        self.timeout = timeout

    def _open(self, path, **params):
        query = {k: v for k, v in params.items() if v is not None}
        query["apiKey"] = self.api_key
        try:
            return urllib.request.urlopen(urllib.request.Request(f"{BASE}{path}?{urllib.parse.urlencode(query)}",
                                          headers={"User-Agent": "wdc-python-sdk/0.1"}), timeout=self.timeout)
        except urllib.error.HTTPError as e:
            # "from None" keeps the URL, which holds the key, out of tracebacks
            raise WDCError(e.code, e.read(500).decode("utf-8", "replace")) from None

    def _json(self, path, **params):
        with self._open(path, **params) as r:
            return json.load(r)

    # one domain
    def domain(self, domain): return self._json("/domain", domain=domain)
    def whois(self, domain): return self._json("/domain/whois", domain=domain)
    def live(self, domain): return self._json("/domain/whois/live", domain=domain)
    def parsed(self, domain): return self._json("/domain/whois/parsed", domain=domain)
    def raw(self, domain): return self._json("/domain/whois/raw", domain=domain)
    def historical(self, domain, page=None, size=None):
        return self._json("/domain/whois/historical", domain=domain, page=page, size=size)
    def timeline(self, domain, page=None, size=None):
        return self._json("/domain/whois/timeline", domain=domain, page=page, size=size)

    # reverse lookups
    def by_name(self, name, page=None, size=None): return self._json("/name", name=name, page=page, size=size)
    def by_email(self, email, page=None, size=None): return self._json("/email", email=email, page=page, size=size)
    def by_phone(self, phone, page=None, size=None): return self._json("/phone", phone=phone, page=page, size=size)
    def by_company(self, company, page=None, size=None):
        return self._json("/company", company=company, page=page, size=size)
    def by_keyword(self, keyword, page=None, size=None):
        return self._json("/keyword", keyword=keyword, page=page, size=size)
    def by_nameserver(self, nameserver, page=None, size=None):
        return self._json("/nameserver", nameserver=nameserver, page=page, size=size)

    # daily files
    def download(self, kind, date, out):
        """Save a daily file. kind: nrd, updated, expiring or expired. date: YYYY-MM-DD."""
        if kind not in ("nrd", "updated", "expiring", "expired"):
            raise ValueError("kind must be nrd, updated, expiring or expired")
        with self._open(f"/download/{kind}", date=date) as r, open(out, "wb") as f:
            while chunk := r.read(1 << 16):
                f.write(chunk)
        return out
