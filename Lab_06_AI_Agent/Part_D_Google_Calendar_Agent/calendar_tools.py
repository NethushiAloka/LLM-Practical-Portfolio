
import os
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Google Calendar permission
SCOPES = [
    "https://www.googleapis.com/auth/calendar.events.owned"
]

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CREDENTIALS_FILE = os.path.join(BASE_DIR, "credentials.json")
TOKEN_FILE = os.path.join(BASE_DIR, "token.json")

TIMEZONE = ZoneInfo("Asia/Colombo")


def get_calendar_service():

    credentials = None

    # Load previously saved authentication
    if os.path.exists(TOKEN_FILE):
        credentials = Credentials.from_authorized_user_file(
            TOKEN_FILE, SCOPES
        )

    # Refresh or request Google authorization
    if credentials and credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    if not credentials or not credentials.valid:

        flow = InstalledAppFlow.from_client_secrets_file(
            CREDENTIALS_FILE,
            SCOPES
        )

        credentials = flow.run_local_server(port=0)

        # Save authentication token locally
        with open(TOKEN_FILE, "w") as token:
            token.write(credentials.to_json())

    service = build(
        "calendar",
        "v3",
        credentials=credentials
    )

    return service


# TOOL 1: Check Today's Schedule
def get_today_schedule():

    try:
        service = get_calendar_service()

        now = datetime.now(TIMEZONE)

        start_of_day = now.replace(
            hour=0, minute=0, second=0, microsecond=0
        )

        end_of_day = start_of_day + timedelta(days=1)

        events_result = service.events().list(
            calendarId="primary",
            timeMin=start_of_day.isoformat(),
            timeMax=end_of_day.isoformat(),
            maxResults=50,
            singleEvents=True,
            orderBy="startTime"
        ).execute()

        events = events_result.get("items", [])

        if not events:
            return "No events found in today's schedule."

        result = "\nToday's Google Calendar Schedule:\n"

        for event in events:

            start = event["start"].get(
                "dateTime",
                event["start"].get("date")
            )

            result += (
                f"\nEvent: {event.get('summary', 'No title')}"
                f"\nStart: {start}"
                f"\nDescription: {event.get('description', 'No description')}"
                "\n-------------------------"
            )

        return result

    except Exception as error:
        return f"Calendar error: {error}"


# TOOL 2: Create New Calendar Event
def create_calendar_event(title, start_time, end_time, description=""):

    try:
        service = get_calendar_service()

        event = {
            "summary": title,
            "description": description,
            "start": {
                "dateTime": start_time,
                "timeZone": "Asia/Colombo"
            },
            "end": {
                "dateTime": end_time,
                "timeZone": "Asia/Colombo"
            }
        }

        created_event = service.events().insert(
            calendarId="primary",
            body=event
        ).execute()

        return (
            "Event created successfully!\n"
            f"Title: {created_event.get('summary')}\n"
            f"Event ID: {created_event.get('id')}\n"
            f"Link: {created_event.get('htmlLink')}"
        )

    except Exception as error:
        return f"Calendar error: {error}"


# Test the two tools
if __name__ == "__main__":

    print("\n===== GOOGLE CALENDAR TOOLS =====")
    print("1. Check Today's Schedule")
    print("2. Create New Event")
    print("3. Exit")

    choice = input("\nSelect an option: ")

    if choice == "1":

        print(get_today_schedule())

    elif choice == "2":

        title = input("Event title: ")
        start_time = input(
            "Start time (YYYY-MM-DDTHH:MM:SS): "
        )
        end_time = input(
            "End time (YYYY-MM-DDTHH:MM:SS): "
        )
        description = input("Description: ")

        print(
            create_calendar_event(
                title,
                start_time,
                end_time,
                description
            )
        )

    else:
        print("Goodbye!")
