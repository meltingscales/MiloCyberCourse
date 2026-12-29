"""9l demo: is a downloaded file dangerous? Three rules with points, and then: how good are they?

Run it from this folder:  py demo.py
"""
from urllib.parse import urlparse

DOWNLOADS = [
    ("https://files.harborbikes.example/manual.pdf", "good"),
    ("http://203.0.113.9/invoice.pdf.exe", "bad"),
    ("https://harborbikes.example.files-share.test/manual.pdf", "bad"),
    ("https://printer-shop.example/driver.exe", "good"),
    ("http://old-museum.example/map.pdf", "good"),
    ("https://cloud-box.test/report.docm", "bad"),
]

# Part 1: the host of an address, and its end
for url, label in DOWNLOADS[:3]:
    host = urlparse(url).hostname
    print(host, "| contains:", "harborbikes.example" in host, "| ends with:", host.endswith(".harborbikes.example"))


# Part 2: rules with points
def reasons(url: str) -> list[tuple[str, int]]:
    host = urlparse(url).hostname
    found = []
    if url.startswith("http://"):
        found.append(("not encrypted", 1))
    if url.endswith(".exe"):
        found.append(("program", 2))
    if "harborbikes.example" in host and not host.endswith(".harborbikes.example"):
        found.append(("imitates us", 3))
    return found


def score(url: str) -> int:
    return sum(points for name, points in reasons(url))


print()
for url, label in DOWNLOADS:
    print(score(url), label, reasons(url))

# Part 3: measure the rules, with several thresholds
print()
for threshold in (1, 2, 3):
    tp = fp = fn = tn = 0
    for url, label in DOWNLOADS:
        flagged = score(url) >= threshold
        if flagged and label == "bad":
            tp += 1
        elif flagged:
            fp += 1
        elif label == "bad":
            fn += 1
        else:
            tn += 1
    print(f"threshold {threshold}: caught {tp}, false alarms {fp}, missed {fn}, left alone {tn}",
          f"| precision {tp / (tp + fp):.2f}, recall {tp / (tp + fn):.2f}")
