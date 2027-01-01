# 9qum — видеоуроки Эльдара

Четыре курса, видео 720×1280 (9:16, H.264 + AAC, faststart — можно сразу встраивать в `<video>`), обложки 720×1280 JPG:

- **«Тогызкумалак с нуля»** — 24 урока на 8 языках сайта (ru, en, kk, tr, uz, ky, es, fr)
  - `togyz/<lang>/<NN>.mp4` — урок NN (01…24); `togyz/<lang>/<NN>.jpg` — обложка
  - урок 25 «Комбинациялар» (kk) — два ролика: `25` (1-бөлім, `lesson_id` combo) и `26` (2-бөлім, `lesson_id` combo_2)
- **«Тогызкумалак с нуля» в 16:9** (1920×1080, обычные видео YouTube, не Shorts) — папка `togyz_h/<lang>/<NN>.mp4` и
  `<NN>.jpg` (обложка 1280×720), курс `togyz_h` в videos.json; на YouTube — плейлисты «Тоғызқұмалақ нөлден» (kk) и
  «Тогызкумалак с нуля» (ru). Готовит студия видео, выкладывается по уроку, как готов.
- **«Шахматы с нуля»** — 28 уроков на 8 языках сайта (ru, en, kk, tr, uz, ky, es, fr)
  - `chess/<lang>/<NN>.mp4` — урок NN (01…28); `chess/<lang>/<NN>.jpg` — обложка
- **«Овари с нуля»** — 28 уроков (ru, en)
  - `oware/<lang>/<NN>.mp4` — урок NN (01…28); `oware/<lang>/<NN>.jpg` — обложка
- **«Мангала с нуля»** — 34 урока (ru, tr)
  - `mangala/<lang>/<NN>.mp4` — урок NN (01…34); `mangala/<lang>/<NN>.jpg` — обложка

Переводы tr/uz/ky/es/fr (тогызкумалак и шахматы) — видео казахского урока, голос ElevenLabs, подписи и экраны телефона
на языке урока; переводы прошли две независимые вычитки. Обновлено 02.12.2026: файлы заменялись по тем же адресам.

`videos.json` — список всех уроков: `course` (`togyz` | `chess` | `oware` | `mangala`), язык, номер, `lesson_id` (как в программе курса на сайте: board, rook, knight, sow, capture…), модуль, название, описание для YouTube, длительность, прямые ссылки `video_url` и `cover_url`.

Прямые ссылки:
- `https://raw.githubusercontent.com/beaheadd/9qum-videos/main/togyz/ru/01.mp4`
- `https://raw.githubusercontent.com/beaheadd/9qum-videos/main/chess/ru/01.mp4`
- `https://raw.githubusercontent.com/beaheadd/9qum-videos/main/oware/ru/01.mp4`
- `https://raw.githubusercontent.com/beaheadd/9qum-videos/main/mangala/ru/01.mp4`

## welcome/ — «Что умеет 9qum» (приветствие с главной)
`welcome/<lang>.mp4` + `welcome/<lang>.jpg` для ru, kk, en, tr, fr, es, uz (720p, ~1 мин). Показывать каждому языку сайта свой ролик;
в `videos.json` — записи с `"course": "welcome"`, `"lang": "<код>"`.

## YouTube: 10 видео в день (с 03.12.2026)
`youtube-plan.py` строит план: каждый день 10 видео из разных потоков (курс + язык), в каждом потоке уроки по порядку;
в каждом дне — все игры и как можно больше языков; время публикации — вечер в стране языка (`publish_at`, UTC).
Результат — `youtube-plan.json` (для загрузчика) и `youtube-plan.md` (для человека). Кто грузит, дописывает каждое
выложенное видео в `youtube-uploaded.json` (`course`, `lang`, `lesson`, `youtube_id`, `date`) — следующий запуск плана
его пропустит. Новые переводы попадают в план сами (их поток начинается с урока 1). Плейлист на YouTube — по полю `playlist`
(`<курс>-<язык>`).

**Срочные (07.12.2026).** Поле `"priority"` в `videos.json` (1, 2, …) — план ставит такие видео **первыми, сегодня,
публикация сразу** (`"publish_at": "now"`), сверх обычных 10 в день; в `youtube-plan.md` — раздел «⚡ Срочно».
Сейчас это урок 25 тоғызқұмалақ «Комбинации» (`25` = 1-я часть, `26` = 2-я часть): kk → ru → en (priority 1–6).
