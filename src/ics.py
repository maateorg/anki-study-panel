"""Export the exams as an iCalendar file, readable by Google Calendar, Outlook or a phone."""
import hashlib
from datetime import date, datetime, timedelta, timezone


def _text(value):
    return value.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _event(day, summary, stamp):
    uid = hashlib.sha1(("%s %s" % (day, summary)).encode()).hexdigest()
    return ["BEGIN:VEVENT", "UID:%s@study-panel" % uid, "DTSTAMP:" + stamp, "DTSTART;VALUE=DATE:" + day.strftime("%Y%m%d"),
            "DTEND;VALUE=DATE:" + (day + timedelta(1)).strftime("%Y%m%d"), "SUMMARY:" + _text(summary), "END:VEVENT"]


def calendar(exams, finish_label):
    """One all-day event per exam, plus one for the day the new cards should be finished."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//study-panel//EN"]
    for e in exams:
        exam, target = date.fromisoformat(e["fecha"]), date.fromisoformat(e["objetivo"])
        lines += _event(exam, e["nombre"], stamp)
        if target != exam:
            lines += _event(target, "%s: %s" % (finish_label, e["nombre"]), stamp)
    return "\r\n".join(lines + ["END:VCALENDAR", ""])
