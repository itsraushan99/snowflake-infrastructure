import os
import sys
import requests
import markdown

# ============================================================
# Read Environment Variables
# ============================================================
 
BASE_URL  = os.getenv("CONFLUENCE_BASE_URL", "")
EMAIL      = os.getenv("CONFLUENCE_EMAIL", "")
API_TOKEN = os.getenv("CONFLUENCE_API_TOKEN")
PAGE_ID   = os.getenv("CONFLUENCE_PAGE_ID", "")

DOCUMENT_PATH = "Documentation/snowflake_documentation.md"

# ============================================================
# Validate Required Variables
# ============================================================

required = {
    "CONFLUENCE_BASE_URL"  : BASE_URL,
    "CONFLUENCE_EMAIL"     : EMAIL,
    "CONFLUENCE_API_TOKEN" : API_TOKEN,
    "CONFLUENCE_PAGE_ID"   : PAGE_ID,
}

missing = [key for key, value in required.items() if not value]

if missing:
    print(f"Missing environment variables: {', '.join(missing)}")
    sys.exit(1)

# ============================================================
# Read Markdown File
# ============================================================

if not os.path.exists(DOCUMENT_PATH):
    print(f"Documentation file not found: {DOCUMENT_PATH}")
    sys.exit(1)

with open(DOCUMENT_PATH, "r", encoding="utf-8") as file:
    markdown_content = file.read()

# ============================================================
# Convert Markdown -> HTML
# ============================================================

html_content = markdown.markdown(
    markdown_content,
    extensions=["tables", "fenced_code"]
)

# ============================================================
# Authentication & Headers
# ============================================================

auth = (EMAIL, API_TOKEN)

headers = {
    "Accept"       : "application/json",
    "Content-Type" : "application/json"
}

# ============================================================
# Get Existing Page Information
# ============================================================

print("Fetching current page information...")

page_url = f"{BASE_URL}/rest/api/content/{PAGE_ID}?expand=version,title"

print("REQUEST URL:", page_url)

response = requests.get(page_url, headers=headers, auth=auth)

print("Response status:", response.status_code)

if response.status_code != 200:
    print("Unable to retrieve Confluence page.")
    print(response.text)
    sys.exit(1)

page = response.json()

page_title     = page["title"]
current_version = page["version"]["number"]

print(f"Current Page Title : {page_title}")
print(f"Current Version    : {current_version}")

# ============================================================
# Build Update Payload
# ============================================================

payload = {
    "id"     : PAGE_ID,
    "type"   : "page",
    "title"  : page_title,
    "version": {
        "number": current_version + 1
    },
    "body": {
        "storage": {
            "value"          : html_content,
            "representation" : "storage"
        }
    }
}

# ============================================================
# Update Page
# ============================================================

print("Updating Confluence page...")

update_url = f"{BASE_URL}/rest/api/content/{PAGE_ID}"

update_response = requests.put(
    update_url,
    json=payload,
    headers=headers,
    auth=auth
)
print("update response : ",update_response)
# ============================================================
# Result
# ============================================================

if update_response.status_code == 200:
    print("========================================")
    print("Confluence page updated successfully.")
    print("========================================")
else:
    print("========================================")
    print("Failed to update Confluence page.")
    print(update_response.status_code)
    print(update_response.text)
    print("========================================")
    sys.exit(1)
