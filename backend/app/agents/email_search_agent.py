from app.services.company_search_service import get_company_emails
from app.core.runtime_state import logs


def email_search_agent(state):
    print("\n--- EMAIL SEARCH AGENT RUNNING ---")
    logs.append("EMAIL SEARCH AGENT RUNNING")

    jobs = state["jobs"]
    company_emails = []

    logs.append(f"Found {len(jobs)} jobs to process")

    for index, job in enumerate(jobs):
        company_name = job["company_name"]
        job_title = job["job_title"]

        print(f"\nProcessing {company_name}")

        logs.append(
            f"[{index + 1}/{len(jobs)}] Searching emails for {company_name}"
        )

        found_emails = get_company_emails(company_name)

        logs.append(
            f"Found {len(found_emails)} emails for {company_name}"
        )

        company_emails.append({
            "company_name": company_name,
            "job_title": job_title,
            "emails": found_emails
        })

    logs.append(
        f"EMAIL SEARCH COMPLETED | Total companies: {len(company_emails)}"
    )

    return {
        "company_emails": company_emails
    }