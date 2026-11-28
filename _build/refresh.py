#!/usr/bin/env python3
"""Daily auto-refresh for Driver.in (run by .github/workflows/auto-refresh.yml).

1. Road, licence, challan, fuel and driver-job headlines from Google News RSS -> data/news.json
2. Validates every YouTube video through oEmbed; drops removed ones, refreshes titles -> data/videos.json
3. Tries to refresh city fuel prices with strict validation -> data/fuel.json

Every step is fail-safe: on any network or parsing problem the previous data is kept,
so the site never goes blank. Standard library only.
"""
import datetime as dt
import email.utils
import html
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
UA = {"User-Agent": "Mozilla/5.0 (compatible; DriverInRefresh/1.0; +https://driver.in)"}
TODAY = dt.date.today()


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def load(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


# ------------------------------------------------------------------ news
QUERIES = ['"driving licence" India', 'Parivahan OR Sarathi licence', '"e-challan" OR "traffic challan"', '"traffic rules" India', '"road safety" India',
           'MoRTH road transport', '"petrol price" OR "diesel price" India', 'FASTag OR toll plaza NHAI', '"driver jobs" OR "cab drivers" India', '"electric vehicle" charging India']
KEEP = re.compile(r"licen[cs]e|driv|traffic|challan|road|highway|expressway|rto|parivahan|sarathi|petrol|diesel|fuel|fastag|toll|morth|nhai|vehicle|helmet|seat ?belt|\bev\b|electric|cab|taxi|truck|transport|accident", re.I)
DROP = re.compile(r"horoscope|cricket score|box office|bollywood", re.I)


def refresh_news():
    seen, items = set(), []
    for q in QUERIES:
        url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q + " when:10d", "hl": "en-IN", "gl": "IN", "ceid": "IN:en"})
        try:
            root = ET.fromstring(get(url))
        except Exception as e:
            print("news: %s failed (%s)" % (q, e))
            continue
        for it in root.iter("item"):
            title = html.unescape((it.findtext("title") or "").strip())
            src = it.find("source")
            source = src.text.strip() if src is not None and src.text else ""
            if source and title.endswith(" - " + source):
                title = title[: -len(" - " + source)]
            key = re.sub(r"\W+", " ", title.lower())[:80]
            if not title or key in seen or not KEEP.search(title) or DROP.search(title):
                continue
            seen.add(key)
            try:
                d = email.utils.parsedate_to_datetime(it.findtext("pubDate")).date().isoformat()
            except Exception:
                d = TODAY.isoformat()
            items.append({"title": title, "url": it.findtext("link") or "", "source": source, "date": d})
    if len(items) < 5:
        print("news: too few items (%d), kept previous data" % len(items))
        return False
    items.sort(key=lambda x: x["date"], reverse=True)
    save("news.json", {"updated": TODAY.isoformat(), "items": items[:90]})
    print("news: %d items" % len(items))
    return True


# ------------------------------------------------------------------ videos
def refresh_videos():
    data = load("videos.json", {"items": []})
    out, changed = [], False
    for v in data.get("items", []):
        url = "https://www.youtube.com/oembed?" + urllib.parse.urlencode({"url": "https://www.youtube.com/watch?v=" + v["id"], "format": "json"})
        try:
            meta = json.loads(get(url, 20))
            if meta.get("title") and meta["title"] != v.get("title"):
                v["title"] = meta["title"]; changed = True
            if meta.get("author_name") and meta["author_name"] != v.get("channel"):
                v["channel"] = meta["author_name"]; changed = True
            out.append(v)
        except urllib.error.HTTPError as e:
            if e.code in (400, 401, 403, 404):
                print("videos: dropped %s (HTTP %s)" % (v["id"], e.code)); changed = True
            else:
                out.append(v)
        except Exception as e:
            print("videos: kept %s (%s)" % (v["id"], e)); out.append(v)
    if changed or not data.get("updated"):
        data["items"] = out
        data["updated"] = TODAY.isoformat()
        save("videos.json", data)
    print("videos: %d valid" % len(out))


# ------------------------------------------------------------------ fuel
CITY_MAP = {"new delhi": "Delhi", "delhi": "Delhi", "mumbai": "Mumbai", "kolkata": "Kolkata", "chennai": "Chennai", "gurgaon": "Gurugram", "gurugram": "Gurugram",
            "noida": "Noida", "chandigarh": "Chandigarh", "lucknow": "Lucknow", "jaipur": "Jaipur", "bangalore": "Bengaluru", "bengaluru": "Bengaluru",
            "hyderabad": "Hyderabad", "trivandrum": "Thiruvananthapuram", "thiruvananthapuram": "Thiruvananthapuram", "bhubaneswar": "Bhubaneswar", "patna": "Patna",
            "pune": "Pune", "ahmedabad": "Ahmedabad", "indore": "Indore", "kochi": "Kochi", "ernakulam": "Kochi"}


def parse_prices(page):
    found = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S | re.I):
        cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S | re.I)]
        if len(cells) < 2:
            continue
        city = CITY_MAP.get(cells[0].lower())
        m = re.search(r"(\d{2,3}\.\d{1,2})", cells[1])
        if city and m and city not in found:
            p = float(m.group(1))
            if 70 <= p <= 150:
                found[city] = p
    return found


def refresh_fuel():
    try:
        petrol = parse_prices(get("https://www.goodreturns.in/petrol-price.html").decode("utf-8", "ignore"))
        diesel = parse_prices(get("https://www.goodreturns.in/diesel-price.html").decode("utf-8", "ignore"))
    except Exception as e:
        print("fuel: kept previous data (%s)" % e)
        return False
    both = {c: {"petrol": round(petrol[c], 2), "diesel": round(diesel[c], 2)} for c in petrol if c in diesel and petrol[c] > diesel[c] * 0.85}
    if len(both) < 8:
        print("fuel: only %d cities parsed, kept previous data" % len(both))
        return False
    old = load("fuel.json", {"cities": {}})
    merged = dict(old.get("cities", {}))
    merged.update(both)
    save("fuel.json", {"date": TODAY.isoformat(), "date_label": TODAY.strftime("%d %B %Y").lstrip("0"), "source": "goodreturns.in", "cities": merged})
    print("fuel: %d cities updated" % len(both))
    return True


if __name__ == "__main__":
    refresh_news()
    refresh_videos()
    refresh_fuel()
