from app.core.runtime_state import logs


def email_filter_agent(state):
    print("\n--- EMAIL FILTER AGENT RUNNING ---")
    logs.append("EMAIL FILTER AGENT RUNNING")

    company_emails = state["company_emails"]
    researched_companies = state["researched_companies"]

    merged_companies = []

    # Create lookup table for company research
    research_lookup = {
        (
            company["company_name"],
            company["job_title"]
        ): company
        for company in researched_companies
    }

    for company in company_emails:
        company_name = company["company_name"]
        job_title = company["job_title"]

        logs.append(f"Merging data for {company_name}")

        research = research_lookup.get(
            (company_name, job_title),
            {}
        )

        emails = company["emails"]

        best_email = emails[0] if emails else None

        merged_companies.append({
            "company_name": company_name,
            "job_title": job_title,
            "company_email": best_email,
            "company_info": research.get("company_info", "")
        })

        print(f"{company_name} -> {best_email}")

    logs.append(
        f"Merged {len(merged_companies)} companies"
    )

    return {
        "companies": merged_companies
    }