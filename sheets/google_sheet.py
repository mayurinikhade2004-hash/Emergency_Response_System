import gspread

from oauth2client.service_account import ServiceAccountCredentials

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "sheets/credentials.json",
    scope
)

client = gspread.authorize(creds)

sheet = client.open("EmergencyLogs").sheet1

def save_to_sheet(name, emergency, location, status):

    data = [
        name,
        emergency,
        location,
        status
    ]

    sheet.append_row(data)

    print("Data Saved To Google Sheet")