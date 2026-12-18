import json
import re
import urllib.request
from bs4 import BeautifulSoup
import pandas as pd

PAGE_URL = "https://sibgeomet.ru"
TARGET_GROUP = "ТТ-25"

def run():
    req = urllib.request.Request(PAGE_URL, headers={"User-Agent": "Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
    soup = BeautifulSoup(html, "html.parser")

    file_url = None
    for a in soup.find_all("a", href=True):
        href = a.get("href", "")
        if "raspisanie" in href.lower() and re.search(r"\.(xlsx?|csv)$", href, re.I):
            file_url = href if href.startswith("http") else "https://sibgeomet.ru" + href
            break

    if not file_url:
        print("Файл расписания не найден на странице")
        return

    urllib.request.urlretrieve(file_url, "temp.xlsx")
    df = pd.read_excel("temp.xlsx", header=None)

    group_col = None
    for r in range(min(15, len(df))):
        for c in range(len(df.columns)):
            val = str(df.iat[r, c])
            if TARGET_GROUP in val:
                group_col = c
                break
        if group_col is not None:
            break

    if group_col is None:
        print("Столбец группы ТТ-25 не найден")
        return

    day_map = {
        "ПОНЕДЕЛЬНИК": "1",
        "ВТОРНИК": "2",
        "СРЕДА": "3",
        "ЧЕТВЕРГ": "4",
        "ПЯТНИЦА": "5",
        "СУББОТА": "6"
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
                result.setdefault(cur_day, list())

        if not cur_day:
            continue

        pair_val = str(df.iat[r, 1]).strip() if len(df.columns) > 1 else ""
        if pair_val.endswith(".0"):
            pair_val = pair_val.replace(".0", "")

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

            result.get(cur_day).append({
                "n": int(pair_val),
                "s": subj.replace("\n", " "),
                "r": room,
                "t": teacher
            })

    if result:
        with open("schedule.json", "w", encoding="utf-8") as f:
            json.dump({"fileUrl": file_url, "days": result}, f, ensure_ascii=False, indent=2)
        print("Расписание успешно обновлено:", file_url)

if __name__ == "__main__":
    run()
    