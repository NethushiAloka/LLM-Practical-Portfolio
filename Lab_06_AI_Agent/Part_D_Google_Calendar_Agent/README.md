# Part D – Google Calendar AI Agent

## 1. Introduction

This part extends the AI Agent by integrating Google Calendar API.

The system provides two main calendar operations:

1. Check Today's Schedule
2. Create New Calendar Event

Google OAuth 2.0 authentication is used to securely access the user's Google Calendar.

## 2. Technologies Used

- Python
- Google Calendar API
- Google OAuth 2.0
- Google API Python Client
- Google Auth
- Google Auth OAuthlib

## 3. Google Calendar Authentication

The Google Cloud project was created and Google Calendar API was enabled.

OAuth 2.0 Desktop Application credentials were configured.

The following OAuth scope was added:

`https://www.googleapis.com/auth/calendar.events.owned`

The application uses OAuth authentication to access the user's own Google Calendar.

## 4. Implemented Tools

### 4.1 Check Today's Schedule

This tool retrieves calendar events scheduled for the current day.

It displays:
- Event title
- Start time
- Event description

If there are no events, the system displays an appropriate message.

### 4.2 Create New Calendar Event

This tool creates a new event in the user's primary Google Calendar.

The user provides:
- Event title
- Start date and time
- End date and time
- Event description

The system returns the created event details and Google Calendar link.

## 5. Project Structure

```text
Part_D_Google_Calendar_Agent/
│
├── credentials.json
├── token.json
├── calendar_tools.py
├── README.md
│
└── screenshots/
    ├── D01_Todays_Schedule_Test.png
    └── D02_Create_Calendar_Event.png
```

**Security Note:** The credentials.json and token.json files contain sensitive authentication information. They must not be shared publicly or uploaded to public repositories.

## 6. How to Run

Open PowerShell and navigate to the main project directory.

```powershell
cd "C:\Users\NSBMIT\Lab_06_AI_Agent"
```

Run the Calendar Tools application:

```powershell
python .\Part_D_Google_Calendar_Agent\calendar_tools.py
```

Select an option from the menu:

1. Check Today's Schedule
2. Create New Event
3. Exit

## 7. Testing and Results

The following tests were performed:

| Test | Description | Result |
|---|---|---|
| OAuth Authentication | Connected the application to Google Account | Passed |
| Today's Schedule | Retrieved the current day's calendar events | Passed |
| Create Event | Successfully created a Google Calendar event | Passed |
| Event Verification | Verified the created event using the Calendar API | Passed |

## 8. Conclusion

The Google Calendar integration successfully extends the AI Agent with calendar management capabilities.

The application can retrieve the user's daily schedule and create new calendar events using Google Calendar API and OAuth 2.0 authentication.