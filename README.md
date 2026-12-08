# Python SDK

Python client for the WHOIS Data Center `/v4` API. Standard library only.

## Requirements
Python 3.8+ and a paid API key: https://app.whoisdatacenter.com/sign-up

## Install
```bash
pip install git+https://github.com/WhoisDataCenter-com/python-sdk
```

## Use
```python
from wdc import Client

wdc = Client("YOUR_API_KEY")            # or set WDC_API_KEY
print(wdc.domain("example.com"))
print(wdc.by_email("admin@example.com", size=10))
wdc.download("nrd", "2026-12-01", "nrd.zip")
```

| Method | Endpoint |
|---|---|
| `domain`, `whois`, `live`, `parsed`, `raw`, `historical`, `timeline` | `/v4/domain...` |
| `by_name`, `by_email`, `by_phone`, `by_company`, `by_keyword`, `by_nameserver` | reverse lookups |
| `download` | `/v4/download/{nrd,updated,expiring,expired}` |

Errors raise `WDCError` with `.status`. Calls use API credits. WHOIS records older than 5 years are not served.

Docs: https://whoisdatacenter.com/api-documentation/
