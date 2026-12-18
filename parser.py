import datetime
import json
import os
import re
import urllib.parse
import urllib.request
from bs4 import BeautifulSoup
import pandas as pd

BASE = "https://www.sibgeomet.ru"
PATHS = [
    "/students/educational-programs/",
    "/students/raspisanie-sgfk/",
    "/"
]
DAYS_SHORT = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

def encode_url(url):
    parts = urllib.parse.urlsplit(url)
    encoded_path = urllib.parse.quote(urllib.parse.unquote(parts.path), safe="/:@!$&'()*+,;=")
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, encoded_path, parts.query, parts.fragment))

def find_all_excel_urls():
    urls = []
    for path in PATHS:
        page_url = BASE + path
        try:
            req = urllib.request.Request(page_url, headers={"User-Agent": "Mozilla/5.0"})
            html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
            soup = BeautifulSoup(html, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a.get("href", "")
                if re.search(r"\.(xlsx?|csv)(\?.*)?$", href, re.I):
                    raw_url = href if href.startswith("http") else BASE + (href if href.startswith("/") else "/" + href)
                    enc = encode_url(raw_url)
                    if enc not in urls:
                        urls.append(enc)
        except Exception as e:
            print("Ошибка чтения страницы:", page_url, e)
    return urls

def is_target_group(val):
    clean = re.sub(r"[\s\-_]", "", str(val).upper())
    return "ТТ25" in clean or "TT25" in clean

def parse_excel_file(file_url):
    ext = ".xls" if ".xls" in file_url.lower() and ".xlsx" not in file_url.lower() else ".xlsx"
    temp_file = "temp" + ext
    try:
        req = urllib.request.Request(file_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as resp, open(temp_file, "wb") as out:
            out.write(resp.read())
        df = pd.read_excel(temp_file, header=None)
    except Exception as e:
        print("Пропускаю файл (не удалось открыть):", file_url, e)
        return {}

    group_col = None
    for r in range(min(20, len(df))):
        for c in range(len(df.columns)):
            if is_target_group(df.iat[r, c]):
                group_col = c
                break
        if group_col is not None:
            break

    if group_col is None:
        print("В этом файле нет группы ТТ-25:", file_url)
        return {}

    room_col = group_col + 1
    for c in range(group_col + 1, min(group_col + 4, len(df.columns))):
        header_txt = " ".join(str(df.iat[r, c]) for r in range(min(15, len(df))) if pd.notna(df.iat[r, c])).lower()
        if "ауд" in header_txt:
            room_col = c
            break

    valid_pairs = ("1", "2", "3", "4", "5", "6")
    parsed_days = {}
    cur_key = None

    for r in range(len(df)):
        left_cell = str(df.iat[r, 0]) if pd.notna(df.iat[r, 0]) else ""
        m = re.search(r"(\d{2})\.(\d{2})\.(\d{4})", left_cell)
        if m:
            dt = datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
            cur_key = dt.isoformat()
            label = f"{DAYS_SHORT[dt.weekday()]} {dt.strftime('%d.%m')}"
            parsed_days[cur_key] = {"date": cur_key, "dow": dt.isoweekday(), "label": label, "lessons": []}

        if not cur_key:
            continue

        pair_val = str(df.iat[r, 1]).strip().replace(".0", "") if len(df.columns) > 1 and pd.notna(df.iat[r, 1]) else ""
        if pair_val in valid_pairs:
            subj = str(df.iat[r, group_col]).strip() if pd.notna(df.iat[r, group_col]) else ""
            if not subj or subj.lower() in ("окно", "nan"):
                continue

            room = "—"
            if room_col < len(df.columns) and pd.notna(df.iat[r, room_col]):
                r_val = str(df.iat[r, room_col]).strip().replace(".0", "")
                if r_val and r_val.lower() != "nan":
                    room = r_val

            teacher = ""
            if r + 1 < len(df) and pd.notna(df.iat[r + 1, group_col]):
                t_val = str(df.iat[r + 1, group_col]).strip()
                if t_val and t_val.lower() != "nan":
                    teacher = t_val.replace("\n", " / ")

            parsed_days[cur_key]["lessons"].append({
                "n": int(pair_val),
                "s": subj.replace("\n", " "),
                "r": room,
                "t": teacher
            })

    return {k: v for k, v in parsed_days.items() if len(v["lessons"]) > 0}

def run():
    merged = {}
    if os.path.exists("schedule.json"):
        try:
            with open("schedule.json", "r", encoding="utf-8") as f:
                old_data = json.load(f)
                for item in old_data.get("schedule", []):
                    merged[item["date"]] = item
        except Exception:
            pass

    urls = find_all_excel_urls()
    print("Найдено Excel-файлов на сайте:", len(urls))
    for u in urls:
        print(" ->", u)

    if not urls:
        return

    for url in reversed(urls[:6]):
        days_data = parse_excel_file(url)
        if days_data:
            print("Извлечены дни:", list(days_data.keys()))
            for k, v in days_data.items():
                merged[k] = v

    today_iso = (datetime.datetime.utcnow() + datetime.timedelta(hours=7)).date().isoformat()
    final_list = [v for k, v in sorted(merged.items()) if k >= today_iso]

    if final_list:
        with open("schedule.json", "w", encoding="utf-8") as f:
            json.dump({"schedule": final_list}, f, ensure_ascii=False, indent=2)
        print("УСПЕХ! Сохранено актуальных дней в schedule.json:", len(final_list))
    else:
        print("Актуальных дней на сегодня и будущее не найдено.")

if __name__ == "__main__":
    run()
