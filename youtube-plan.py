# План выгрузки на YouTube: каждый день 10 видео — 10 разных «потоков» (курс + язык), в каждом потоке уроки строго по порядку.
# Цель (владелец 02.12): как можно быстрее присутствовать на всех языках, чтобы поиск YouTube на любом языке приводил к нам.
#
# Алгоритм (на каждый день):
#   1. Потоки = все пары (курс, язык) из videos.json, кроме welcome; следующий урок потока = первый, которого нет в youtube-uploaded.json.
#   2. Кандидаты сортируются: сначала те, кто меньше всего выложил (уравниваем языки), затем приоритет курса
#      (шахматы → тоғызқұмалақ → овари → мангала → калах), затем приоритет языка для этого курса (главные языки игры первыми).
#   3. Слоты дня заполняются жадно: при равенстве — язык, которого сегодня ещё нет, затем игра, которой сегодня ещё нет
#      (в каждом дне — все языки и все игры).
#   4. Время публикации — вечер в стране языка (publish_at, UTC): видео грузятся заранее как private с отложенной публикацией.
# Новые переводы (например, мангала en/kk) сами попадают в план при следующем запуске — их поток начинается с урока 1.
#
# Usage: python3 youtube-plan.py [дней=30] [--start YYYY-MM-DD] [--per-day 10]
#   → youtube-plan.json (машинный) и youtube-plan.md (для человека). Уже выложенные — youtube-uploaded.json:
#   [{"course": "chess", "lang": "ru", "lesson": 1, "youtube_id": "…", "date": "2026-12-03"}, …] (дописывает тот, кто грузит).
import json, os, sys, datetime as dt
args = sys.argv[1:]; DAYS = int(args[0]) if args and args[0].isdigit() else 30
START = dt.date.fromisoformat(args[args.index("--start") + 1]) if "--start" in args else dt.date.today() + dt.timedelta(days=1)
PER_DAY = int(args[args.index("--per-day") + 1]) if "--per-day" in args else 10
COURSE_ORDER = ["chess", "togyz", "oware", "mangala", "kalah"]
LANG_ORDER = {   # главные языки игры — первыми
    "chess": ["ru", "en", "es", "fr", "tr", "kk", "uz", "ky", "ko", "ur"],
    "togyz": ["kk", "ru", "ky", "en", "uz", "tr", "es", "fr", "ko", "ur"],
    "oware": ["fr", "en", "ru", "kk", "es", "tr", "uz", "ky", "ko", "ur"],
    "mangala": ["tr", "ru", "en", "kk", "uz", "ky", "es", "fr", "ko", "ur"],
    "kalah": ["en", "ru", "es", "fr", "tr", "kk", "uz", "ky"]}
PUBLISH_UTC = {"ru": "15:00", "kk": "13:00", "uz": "14:00", "ky": "13:00", "tr": "16:00", "en": "17:00", "es": "17:00", "fr": "17:00", "ko": "10:00", "ur": "14:00"}

V = json.load(open("videos.json"))["items"]
done = {(x["course"], x["lang"], x["lesson"]) for x in (json.load(open("youtube-uploaded.json")) if os.path.exists("youtube-uploaded.json") else [])}
streams = {}
for x in sorted(V, key=lambda x: x["lesson"]):
    if x["course"] == "welcome": continue
    streams.setdefault((x["course"], x["lang"]), []).append(x)
pos = {k: sum(1 for x in v if (k[0], k[1], x["lesson"]) in done) for k, v in streams.items()}
nxt = {k: [x for x in v if (k[0], k[1], x["lesson"]) not in done] for k, v in streams.items()}
prio = lambda k: (pos[k], COURSE_ORDER.index(k[0]) if k[0] in COURSE_ORDER else 9,
                  LANG_ORDER.get(k[0], []).index(k[1]) if k[1] in LANG_ORDER.get(k[0], []) else 9)
plan = []
for d in range(DAYS):
    day = START + dt.timedelta(days=d); cand = sorted((k for k in nxt if nxt[k]), key=prio)
    if not cand: break
    pick = []                               # жадно: меньше выложено → новый язык → другая игра → приоритеты
    while len(pick) < PER_DAY:
        rest = [k for k in cand if k not in pick]
        if not rest: break
        ul = lambda k: sum(1 for q in pick if q[1] == k[1]); uc = lambda k: sum(1 for q in pick if q[0] == k[0])
        pick.append(min(rest, key=lambda k: (pos[k], ul(k), uc(k)) + prio(k)[1:]))
    for k in pick:
        x = nxt[k].pop(0); pos[k] += 1
        plan.append({"date": day.isoformat(), "publish_at": f"{day.isoformat()}T{PUBLISH_UTC.get(k[1], '15:00')}:00Z",
                     "course": k[0], "lang": k[1], "lesson": x["lesson"], "of": len(streams[k]), "youtube_title": x["youtube_title"],
                     "description": x["description"], "video_url": x["video_url"], "cover_url": x["cover_url"],
                     "playlist": f"{k[0]}-{k[1]}"})
json.dump({"generated": dt.date.today().isoformat(), "per_day": PER_DAY, "items": plan}, open("youtube-plan.json", "w"), ensure_ascii=False, indent=1)
left = sum(len(v) for v in nxt.values())
with open("youtube-plan.md", "w") as f:
    f.write(f"# План YouTube: {PER_DAY} видео в день\n\nПотоков (курс·язык): {len(streams)}. В плане {len(plan)} видео на "
            f"{len({p['date'] for p in plan})} дн. Осталось после плана: {left}.\n\n")
    for day in sorted({p["date"] for p in plan}):
        f.write(f"## {day}\n" + "".join(f"- {p['course']} · {p['lang']} · урок {p['lesson']}/{p['of']} — {p['youtube_title']} "
                                          f"(публикация {p['publish_at'][11:16]} UTC)\n" for p in plan if p["date"] == day) + "\n")
print(f"потоков {len(streams)}, в плане {len(plan)} видео, осталось {left}")
