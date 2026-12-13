#!/usr/bin/env python3
"""Generate XMLTV guide for ES.TV (writes estv_epg.xml, channel id ES.TV).

The daily schedule below is hardcoded from TV Passport
(https://www.tvpassport.com/tv-listings/stations/estv/14987), Eastern time.
The broadcast day runs 6:00 AM -> 6:00 AM. Update DAY when the lineup changes.
Run daily (e.g. in update-epg.yml) so the guide always covers DAYS_AHEAD days.
"""
from datetime import datetime, timedelta, date
from zoneinfo import ZoneInfo
from xml.sax.saxutils import escape

TZ = ZoneInfo("America/New_York")
CHANNEL_ID = "ES.TV"
CHANNEL_NAME = "ES.TV"
DAYS_BACK = 1
DAYS_AHEAD = 14
OUT = "estv_epg.xml"

ESTV = "ES.TV"
IDENT = "Entertainment interviews and celebrity news."
MATT = ("Best Mattress Topper Ever!", "Back Pain? Hip? Sleep well thanks to this cooling topper!")
BATH = ("Bathroom Makeover", "Transform your bath affordably in just one day!")
PAID = ("Paid Programming", "Paid programming.")
ATH = ("The American Athlete", "One-on-one interviews with sports superstars.")

def e(guest, desc):
    return (f"{ESTV}: {guest}", desc)

RD = e("Rhys Darby", "Sally Field; the cast of \"Widow's Bay\"; Rhys Darby; Brendan Fraser; Vanessa Graddick; music duo KAIRO.")
EB = e("Emily Blunt", "Emily Blunt; Nicholas Galitzine; Tom Felton (\"They Will Kill You\"); the cast of \"Anaconda\"; Bobbie Oliver; India Shawn.")
BC = e("Bryan Cranston", "Bryan Cranston; Veronica Falcon; the cast of \"Remarkably Bright Creatures\"; Jason Bateman; Tobe Hixx; band 2BYG.")
AH = e("Anne Hathaway", "Anne Hathaway; Olivia Newman and Shelby Van Pelt; Chris O'Dowd; Colman Domingo; Tina Kim; Sombr.")
VF = e("Vivica A. Fox", "Colman Domingo; Vivica A. Fox; Ludi Lin; Ginnifer Goodwin; Mark Serritella; Duran Duran.")
ST = e("Stanley Tucci", "Stanley Tucci; Adeline Rudolph; Nicholas Braun; Rachel McAdams; Jeff MacKinnon; Jenna Raine.")
SB = e("Sterling K. Brown", "Sterling K. Brown; Emily Blunt; Tati Gabrielle; Jesse Eisenberg; Justine Marino; OneRepublic.")
KU = e("Karl Urban", "Karl Urban; Janelle Monae; Josh O'Connor; Morena Baccarin; Jim Ruel; Teddy Swims.")
AM = e("Alfred Molina", "Steven Spielberg; Jessica McNamee; Alfred Molina; Ice Spice; Paul Kim; Lady Gaga and Doechii.")
KI = ("Kickin' It: With Byron Allen", "Sandra Bullock and Nicole Kidman; Domhnall Gleeson; Gal Gadot; Dave Franco; J.J. Abrams; Josh Brolin; Lana Condor; Walton Goggins; JISOO.")
EN = ("Entertainers: With Byron Allen", "Liam Neeson; Lin Shaye; Willem Dafoe; Shailene Woodley; Robert Pattinson; Emmy Rossum; Jo Koy; Isabel May; Clean Bandit.")
BP = ("Natural Blood Pressure Management", "Red Spinach-Potassium Nitrate combination plus 8 natural dietary blood pressure regulators.")
AB = ("The Aging Brain", "Learn what's behind mental decline with age, and how to improve memory, focus and concentration.")

# (start "HH:MM" Eastern, title, description) - broadcast day 06:00 -> 06:00
DAY = [
    ("06:00", *MATT), ("07:00", *BATH), ("08:30", *PAID),
    ("09:00", *RD), ("09:30", *EB), ("10:00", *ATH), ("10:30", *BC),
    ("11:00", *AH), ("11:30", *VF), ("12:00", *ST), ("12:30", *SB),
    ("13:00", *KU), ("13:30", *AM), ("14:00", *KI),
    ("15:00", *RD), ("15:30", *EB), ("16:00", *ATH), ("16:30", *BC),
    ("17:00", *AH), ("17:30", *VF), ("18:00", *ST), ("18:30", *SB),
    ("19:00", *KU), ("19:30", *AM), ("20:00", *EN),
    ("21:00", *RD), ("21:30", *EB), ("22:00", *ATH), ("22:30", *BC),
    ("23:00", *AH), ("23:30", *VF), ("00:00", *ST), ("00:30", *SB),
    ("01:00", *KU), ("01:30", *AM), ("02:00", *KI),
    ("03:00", *PAID), ("03:30", *PAID), ("04:00", *BP), ("05:00", *AB),
]

def fmt(dt):
    return dt.strftime("%Y%m%d%H%M%S %z")

def build():
    today = datetime.now(TZ).date()
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<tv generator-info-name="swaagtv-epg">',
           f'  <channel id="{CHANNEL_ID}">',
           f'    <display-name>{CHANNEL_NAME}</display-name>',
           '  </channel>']
    for offset in range(-DAYS_BACK, DAYS_AHEAD + 1):
        day = today + timedelta(days=offset)
        starts = []
        for hhmm, title, desc in DAY:
            h, m = map(int, hhmm.split(":"))
            d = day if h >= 6 else day + timedelta(days=1)
            starts.append((datetime(d.year, d.month, d.day, h, m, tzinfo=TZ), title, desc))
        for i, (start, title, desc) in enumerate(starts):
            if i + 1 < len(starts):
                stop = starts[i + 1][0]
            else:
                stop = datetime(day.year, day.month, day.day, 6, 0, tzinfo=TZ) + timedelta(days=1)
            out.append(f'  <programme start="{fmt(start)}" stop="{fmt(stop)}" channel="{CHANNEL_ID}">')
            out.append(f'    <title lang="en">{escape(title)}</title>')
            out.append(f'    <desc lang="en">{escape(desc)}</desc>')
            out.append('  </programme>')
    out.append('</tv>')
    return "\n".join(out) + "\n"

if __name__ == "__main__":
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(build())
    print(f"Wrote {OUT}")


def fetch_estv(days):
    """Hook for update_epg.py: returns ([(start_dt, title, desc)], end_dt)."""
    today = datetime.now(TZ).date()
    events = []
    for n in range(-1, days):
        day = today + timedelta(days=n)
        for hhmm, title, desc in DAY:
            h, m = map(int, hhmm.split(":"))
            d = day if h >= 6 else day + timedelta(days=1)
            events.append((datetime(d.year, d.month, d.day, h, m, tzinfo=TZ), title, desc))
    last = today + timedelta(days=days)
    end = datetime(last.year, last.month, last.day, 6, 0, tzinfo=TZ)
    return events, end
