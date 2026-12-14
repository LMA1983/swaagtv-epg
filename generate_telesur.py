"""teleSUR English (TelesurEnglish.ve): daily loop for swaagtv-epg.

teleSUR's own schedule page fills its listings in with JavaScript, so there is
nothing to scrape. This repeats a fixed 24-hour broadcast day (06:00 Caracas
time, UTC-4, no DST) every day, taken from teleSUR English's published
schedule for Mon 16 Nov 2026. Edit SCHEDULE by hand if the lineup changes.

Each entry is (minutes after 06:00, duration in minutes, title).
"""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Caracas")  # UTC-4, no DST

SCHEDULE = [
    (0, 30, 'CITY OF STORIES RUSSIA'),
    (30, 30, 'FROM THE SOUTH'),
    (60, 30, 'BETWEEN BORDERS'),
    (90, 30, 'FROM THE SOUTH'),
    (120, 30, 'DOTTING THE i: UENO BANK: THE HEIST OF THE CENTURY IN PARAGUAY'),
    (150, 30, 'FROM THE SOUTH'),
    (180, 30, 'ATOMUN'),
    (210, 30, 'FROM THE SOUTH'),
    (240, 30, 'CITY OF STORIES RUSSIA'),
    (270, 30, 'FROM THE SOUTH'),
    (300, 30, "teleSUR REPORTS: PACHAMAMA'S COLORS"),
    (330, 30, 'FROM THE SOUTH'),
    (360, 30, 'BETWEEN BORDERS'),
    (390, 30, 'FROM THE SOUTH'),
    (420, 60, 'DOCUMENTARIES: teleSUR THE MEDIA OF WAR'),
    (480, 30, 'ATOMUN'),
    (510, 30, 'FROM THE SOUTH'),
    (540, 30, 'DOTTING THE i: UENO BANK: THE HEIST OF THE CENTURY IN PARAGUAY'),
    (570, 30, 'REAL LIVES'),
    (600, 30, 'CITY OF STORIES RUSSIA'),
    (630, 30, 'FROM THE SOUTH'),
    (660, 30, 'GUIDE YOUR BODY'),
    (690, 30, "teleSUR REPORTS: PACHAMAMA'S COLORS"),
    (720, 30, 'DOTTING THE i: UENO BANK: THE HEIST OF THE CENTURY IN PARAGUAY'),
    (750, 30, 'FROM THE SOUTH'),
    (780, 60, 'CHINA NOW'),
    (840, 30, 'GUIDE YOUR BODY'),
    (870, 30, 'FROM THE SOUTH'),
    (900, 60, 'DOCUMENTARIES: teleSUR THE MEDIA OF WAR'),
    (960, 30, 'BETWEEN BORDERS'),
    (990, 30, 'FROM THE SOUTH'),
    (1020, 30, 'GUIDE YOUR BODY'),
    (1050, 30, 'CITY OF STORIES RUSSIA'),
    (1080, 30, 'DOTTING THE i: UENO BANK: THE HEIST OF THE CENTURY IN PARAGUAY'),
    (1110, 30, 'FROM THE SOUTH'),
    (1140, 30, 'ATOMUN'),
    (1170, 30, "teleSUR REPORTS: PACHAMAMA'S COLORS"),
    (1200, 30, 'BETWEEN BORDERS'),
    (1230, 30, 'FROM THE SOUTH'),
    (1260, 60, 'CHINA NOW'),
    (1320, 30, 'DOTTING THE i: UENO BANK: THE HEIST OF THE CENTURY IN PARAGUAY'),
    (1350, 30, 'FROM THE SOUTH'),
    (1380, 30, 'CITY OF STORIES RUSSIA'),
    (1410, 30, 'FROM THE SOUTH'),
]


def fetch_telesur(days):
    now = datetime.now(TZ)
    # start one broadcast day back so the 00:00-06:00 tail of "yesterday" is covered
    first = datetime(now.year, now.month, now.day, 6, 0, tzinfo=TZ) - timedelta(days=1)
    events = []
    for n in range(days + 1):
        base = first + timedelta(days=n)
        for off, _dur, title in SCHEDULE:
            events.append((base + timedelta(minutes=off), title, ""))
    end = first + timedelta(days=days + 1)
    return events, end
