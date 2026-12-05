import time
import requests

def check_urls(targets):
    output = []
    for target in targets:
        start = time.perf_counter()
        try:
            response = requests.get(target["url"], timeout=target.get("timeout", 5))
            output.append({"name": target["name"], "url": target["url"],
                           "available": response.status_code < 500,
                           "status_code": response.status_code,
                           "latency_ms": round((time.perf_counter()-start)*1000, 2)})
        except requests.RequestException as exc:
            output.append({"name": target["name"], "url": target["url"],
                           "available": False, "error": str(exc), "latency_ms": None})
    return output
