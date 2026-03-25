from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
import os
from dotenv import load_dotenv

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SHEET_ID = os.getenv("SHEET_ID")

# FIXED PATH (AUTO-DETECT)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

creds = Credentials.from_service_account_file(
    os.path.join(BASE_DIR, "credentials.json"),
    scopes=SCOPES
)

service = build("sheets", "v4", credentials=creds)

def read_sheet(range_name="Sheet1!A1:C10"):
    sheet = service.spreadsheets()
    result = sheet.values().get(
        spreadsheetId=SHEET_ID,
        range=range_name
    ).execute()
    return result.get("values", [])

def write_sheet(data, range_name="Sheet1!A1"):
    sheet = service.spreadsheets()
    body = {
        "values": data
    }
    result = sheet.values().update(
        spreadsheetId=SHEET_ID,
        range=range_name,
        valueInputOption="RAW",
        body=body
    ).execute()
    return result