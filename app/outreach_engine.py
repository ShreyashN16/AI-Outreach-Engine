from app.sheet_reader import get_companies
from app.ai_writer import generate_email
from app.email_sender import send_email
from app.cc_resolver import get_cc_emails
import time


def run_outreach(file_path, sector):

    print("Loading companies from Excel...")

    companies = get_companies(file_path, sector)

    print("Companies found:", len(companies))

    for row in companies:

        company = row["company"]
        email = row["email"]
        website = row["website"]
        relevance = row["relevance"]

        if not email or email == "nan":
            print("Skipping (no email):", company)
            continue

        print("Processing:", company)

        email_body = generate_email(company, sector, website, relevance)

        cc_list = get_cc_emails(sector)

        send_email(
            to=email,
            cc=cc_list,
            subject="AI Collaboration Opportunity",
            body=email_body
        )

        print("Email sent successfully")

        time.sleep(10)