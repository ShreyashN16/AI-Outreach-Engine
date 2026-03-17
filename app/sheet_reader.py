import pandas as pd


def get_companies(file_path, sector):

    df = pd.read_excel(file_path, header=2)

    companies = []

    for _, row in df.iterrows():

        company = str(row.get("Exhibitor Name", "")).strip()
        email = str(row.get("Contact Email", "")).strip()
        website = str(row.get("Website", "")).strip()
        relevance = str(row.get("Useful Areas / School of AI Relevance", "")).strip()

        if not email or email == "nan":
            continue

        companies.append({
            "company": company,
            "email": email,
            "website": website,
            "sector": sector,
            "relevance": relevance
        })

    return companies