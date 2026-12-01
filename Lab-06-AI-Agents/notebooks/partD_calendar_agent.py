"""Part D – agent with Google Calendar tools (create an event, check today's schedule).

Needs credentials.json from Google Cloud (OAuth client ID, Desktop app) in this folder.
The first run opens a browser to sign in; the login is then saved in token.json.
"""
import os
from datetime import datetime, timedelta

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from langchain_core.tools import tool

from agent_core import make_llm, chat_loop
from tools import calculator, get_date_time

SCOPES = ["https://www.googleapis.com/auth/calendar"]
TIMEZONE = "Asia/Colombo"


def calendar_service():
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as f:
            f.write(creds.to_json())
    return build("calendar", "v3", credentials=creds)


@tool
def get_today_schedule() -> str:
    """List the events in the user's Google Calendar for today."""
    now = datetime.now().astimezone()
    start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=1)
    events = calendar_service().events().list(
        calendarId="primary", timeMin=start.isoformat(), timeMax=end.isoformat(),
        singleEvents=True, orderBy="startTime").execute().get("items", [])
    if not events:
        return "There are no events in your calendar today."
    lines = []
    for e in events:
        s = e["start"].get("dateTime", e["start"].get("date"))
        time_str = s[11:16] if "T" in s else "all day"
        lines.append(f"- {time_str}: {e.get('summary', '(no title)')}")
    return "Today's schedule:\n" + "\n".join(lines)


@tool
def create_calendar_event(title: str, date: str, start_time: str, duration_minutes: int = 60) -> str:
    """Create a Google Calendar event. date is YYYY-MM-DD, start_time is HH:MM (24-hour)."""
    start = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    end = start + timedelta(minutes=int(duration_minutes))
    event = {"summary": title,
             "start": {"dateTime": start.isoformat(), "timeZone": TIMEZONE},
             "end": {"dateTime": end.isoformat(), "timeZone": TIMEZONE}}
    created = calendar_service().events().insert(calendarId="primary", body=event).execute()
    return f"Created '{title}' on {date} at {start_time} for {duration_minutes} minutes. Link: {created.get('htmlLink')}"


TOOLS = [calculator, get_date_time, get_today_schedule, create_calendar_event]

PROMPT = ("Use get_today_schedule to check today's calendar. To add an event, work out the exact date "
          "(YYYY-MM-DD) and 24-hour start time from the user's request, then call create_calendar_event.")

if __name__ == "__main__":
    calendar_service()  # sign in once at start-up
    chat_loop(make_llm(TOOLS), TOOLS, extra_prompt=PROMPT, title="Part D – Calendar Agent")
