from langgraph.graph import START,StateGraph, END

from app.models.state import GraphState

from app.agents.portal_detector_agent import portal_detector_agent
from app.agents.scraper_agent import scraper_agent
from app.agents.email_search_agent import email_search_agent
from app.agents.email_filter_agent import email_filter_agent
from app.agents.company_research_agent import company_research_agent
from app.agents.email_generator_agent import email_generator_agent


builder = StateGraph(GraphState)

# Nodes
builder.add_node("portal_detector", portal_detector_agent)
builder.add_node("scraper", scraper_agent)
builder.add_node("email_search", email_search_agent)
builder.add_node("email_filter", email_filter_agent)
builder.add_node("company_research", company_research_agent)
builder.add_node("email_generator", email_generator_agent)

# Edges
builder.add_edge(START, "portal_detector")
builder.add_edge("portal_detector", "scraper")

# Parallel execution starts here
builder.add_edge("scraper", "email_search")
builder.add_edge("scraper", "company_research")

# Both branches must complete before Email Filter runs
builder.add_edge("email_search", "email_filter")
builder.add_edge("company_research", "email_filter")

builder.add_edge("email_filter", "email_generator")

builder.add_edge("email_generator", END)
# Compile Graph
graph = builder.compile()