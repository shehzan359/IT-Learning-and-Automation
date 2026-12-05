# Approved website reachability check

## The reported issue
“Is the vendor portal down, or is this just my connection?” Support needs to check a short list of approved sites consistently.

## Automation resolution
Read approved HTTPS URLs from a configuration file, send a request with a short timeout, and record status code or a clear connection error. Use only endpoints the organization allows. A successful HTTP response proves that a request reached a web server; a timeout does not by itself prove a full outage.

## Practical starter
~~~python
from urllib.request import Request, urlopen
from urllib.error import URLError

urls = ["https://example.com"]
for url in urls:
    try:
        request = Request(url, method="HEAD")
        with urlopen(request, timeout=5) as response:
            print(f"{url}: HTTP {response.status}")
    except URLError as error:
        print(f"{url}: check failed ({error.reason})")
~~~
Some sites reject HEAD requests; use GET only if approved and avoid downloading large content.

## Verify
Test with an approved reachable URL and a deliberately invalid test hostname. Include timestamp and error class, not credentials or response bodies. Compare with DNS, proxy, and browser checks before declaring an outage.
