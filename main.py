import requests
from fpdf import FPDF
from datetime import datetime

# -----------------------------
# Fetch GitHub user details
# -----------------------------
def get_user_details(username):
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()
    return {
        "name": data.get("name"),
        "username": data.get("login"),
        "public_repos": data.get("public_repos"),
        "last_updated": data.get("updated_at")
    }

# -----------------------------
# Generate PDF report
# -----------------------------
def generate_pdf(user):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "GitHub Student Summary Report", ln=True)

    pdf.ln(5)
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, f"Name: {user['name']}", ln=True)
    pdf.cell(0, 10, f"Username: {user['username']}", ln=True)
    pdf.cell(0, 10, f"Total Public Repositories: {user['public_repos']}", ln=True)

    # Format last updated date
    last_update = user['last_updated'].replace("T", " ").replace("Z", "")
    pdf.cell(0, 10, f"Last Profile Update: {last_update}", ln=True)

    filename = f"{user['username']}_github_summary.pdf"
    pdf.output(filename)

    print(f"\n✅ PDF Summary Generated: {filename}")


# -----------------------------
# MAIN PROGRAM
# -----------------------------
username = input("Enter GitHub username: ")

user = get_user_details(username)

if not user:
    print("❌ Invalid GitHub username")
    exit()

generate_pdf(user)
