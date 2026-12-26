"""One loop per Render container, independent of Gunicorn worker restarts."""
import os
import time
from urllib.error import URLError
from urllib.request import urlopen


def ping(host):
    try:
        with urlopen(f"https://{host}/", timeout=30) as response:
            print(f"Portfolio keepalive HTTP {response.status}", flush=True)
    except (OSError, URLError) as error:
        print(f"Portfolio keepalive failed: {error}", flush=True)


if __name__ == "__main__":
    host = os.environ["RENDER_EXTERNAL_HOSTNAME"]
    while True:
        time.sleep(14 * 60)
        ping(host)
