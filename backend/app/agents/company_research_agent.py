from app.services.company_search_service import get_company_info
from app.core.runtime_state import logs


def company_research_agent(state):
    print("\n--- COMPANY RESEARCH AGENT RUNNING ---")
    logs.append("COMPANY RESEARCH AGENT RUNNING")

    jobs = state["jobs"]
    researched_companies = []

    logs.append(f"Researching {len(jobs)} companies")

    for index, job in enumerate(jobs):
        company_name = job["company_name"]
        job_title = job["job_title"]

        logs.append(
            f"[{index + 1}/{len(jobs)}] Researching {company_name}"
        )

        company_info = get_company_info(company_name)

        researched_companies.append({
            "company_name": company_name,
            "job_title": job_title,
            "company_info": company_info
        })

    logs.append("COMPANY RESEARCH COMPLETED")

    return {
        "researched_companies": researched_companies
    }