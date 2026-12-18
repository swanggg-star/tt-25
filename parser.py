import json
import re
import urllib.parse
import urllib.request
from bs4 import BeautifulSoup
import pandas as pd

URLS = [
    "https://sibgeomet.ru",
    "https://sibgeomet.ru"
]
TARGET_GROUP = "ТТ-25"

def encode_url(url):
    parts = urllib.parse.urlsplit(url)
    encoded_path = urllib.parse.quote(urllib.parse.unquote(parts.path), safe="/:@!$&'()*+,;=")
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, encoded_path, parts.query, parts.fragment))

def find_excel_url():
    for page_url in URLS:
        try:
            req = urllib.request.Request(page_url, headers={"User-Agent": "Mozilla/5.0"})
            html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
            soup = BeautifulSoup(html, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a.get("href", "")
                text = a.get_text(" ", strip=True).lower()
                if re.search(r"\.(xlsx?|csv)$", href, re.I) and ("raspis" in href.lower() or "распис" in text or "занят" in text):
                    raw_url = href if href.startswith("http") else "https://sibgeomet.ru" + href
                    return encode_url(raw_url)
        except Exception as e:
            print("Ошибка чтения страницы:", page_url, e)
    return None

def run():
    file_url = find_excel_url()
    if not file_url:
        print("Файл расписания не найден на сайте колледжа")
        return

    print("Скачиваю файл:", file_url)
    req = urllib.request.Request(file_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp, open("temp.xlsx", "wb") as out:
        out.write(resp.read())

    df = pd.read_excel("temp.xlsx", header=None)

    group_col = None
    for r in range(min(20, len(df))):
        for c in range(len(df.columns)):
            if TARGET_GROUP in str(df.iat[r, c]):
                group_col = c
                break
        if group_col is not None:
            break

    if group_col is None:
        print("Столбец группы ТТ-25 не найден")
        return

    day_map = {
        "ПОНЕДЕЛЬНИК": "1", "ВТОРНИК": "2", "СРЕДА": "3",
        "ЧЕТВЕРГ": "4", "ПЯТНИЦА": "5", "СУББОТА": "6"
    }
    valid_pairs = ("1", "2", "3", "4", "5", "6")
    room_offsets = (3, 2, 1)

    result = {}
    cur_day = None

    for r in range(len(df)):
        row_str = " ".join(str(x) for x in df.iloc[r].tolist() if pd.notna(x)).upper()
        for d_name, d_num in day_map.items():
            if d_name in row_str:
                cur_day = d_num
                result.setdefault(cur_day, [])

        if not cur_day:
            continue

        pair_val = str(df.iat[r, 1]).strip().replace(".0", "") if len(df.columns) > 1 else ""
        if pair_val in valid_pairs:
            subj = str(df.iat[r, group_col]).strip() if pd.notna(df.iat[r, group_col]) else ""
            if not subj or subj.lower() == "окно":
                continue

            room = "—"
            for offset in room_offsets:
                if group_col + offset < len(df.columns):
                    r_val = str(df.iat[r, group_col + offset]).strip()
                    if r_val and r_val.lower() != "nan":
                        room = r_val.replace(".0", "")
                        break

            teacher = ""
            if r + 1 < len(df) and pd.notna(df.iat[r + 1, group_col]):
                teacher = str(df.iat[r + 1, group_col]).strip().replace("\n", " / ")

            result[cur_day].append({
                "n": int(pair_val),
                "s": subj.replace("\n", " "),
                "r": room,
                "t": teacher
            })

    if result:
        with open("schedule.json", "w", encoding="utf-8") as f:
            json.dump({"fileUrl": file_url, "days": result}, f, ensure_ascii=False, indent=2)
        print("Расписание успешно обновлено!")

if __name__ == "__main__":
    run()
