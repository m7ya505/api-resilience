import time
import requests

def get_with_retry(url, max_retries=4):
    delay = 1
    headers = {"X-Student": "Mohammed"}
    for attempt in range(max_retries):
        try:
            r = requests.get(url, headers=headers, timeout=5)
            # إعادة المحاولة في حال الأخطاء 429 أو 5xx
            if r.status_code == 429 or r.status_code >= 500:
                if attempt < max_retries - 1:
                    time.sleep(delay)
                    delay *= 2
                    continue
            return r
        except requests.exceptions.Timeout:
            if attempt < max_retries - 1:
                time.sleep(delay)
                delay *= 2
                continue
            raise
    return None

if __name__ == "__main__":
    BASE = "https://masar-class-api.a-f-almatrafi.workers.dev/api"
    r = get_with_retry(f"{BASE}/flaky")
    if r:
        print(r.status_code)
import time
import requests

def get_with_retry(url, max_retries=4):
    delay = 1
    headers = {"X-Student": "Mohammed"}
    for attempt in range(max_retries):
        try:
            r = requests.get(url, headers=headers, timeout=5)
            if r.status_code == 429 or r.status_code >= 500:
                if attempt < max_retries - 1:
                    time.sleep(delay)
                    delay *= 2
                    continue
            return r
        except requests.exceptions.Timeout:
            if attempt < max_retries - 1:
                time.sleep(delay)
                delay *= 2
                continue
            raise
    return None

if __name__ == "__main__":
    BASE = "https://masar-class-api.a-f-almatrafi.workers.dev/api"
    r = get_with_retry(f"{BASE}/flaky")
    if r:
        print(r.status_code)
