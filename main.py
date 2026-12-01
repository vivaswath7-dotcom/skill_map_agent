import os
import requests

from dotenv import load_dotenv
from langchain.tools import tool
from langchain_tavily import TavilySearch
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


skill_demand_tool = TavilySearch(
    max_results=5,
    search_depth="advanced",
    tavily_api_key=TAVILY_API_KEY,
)

@tool
def search_jobs(skill: str, location: str) -> list:
    """
    Search for jobs requiring a specific skill using the JSearch API.
    """
    print("\nCalling search_jobs tool")
    print(f"Searching jobs for: {skill} in {location}")
    url = "https://jsearch.p.rapidapi.com/search"
    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": "jsearch.p.rapidapi.com",
    }
    params = {
        "query": f"{skill} in {location}",
        "page": "1",
        "num_pages": "1",
        "country": "in",
        "employment_types": "INTERN,FULLTIME",
        "job_requirements": "no_experience,under_3_years_experience",
    }
    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    jobs = data.get("data", [])
    print(f"Found {len(jobs)} jobs\n")
    results = []
    for job in jobs:

            results.append({
                "title": job.get("job_title", "Not available"),

                "company": job.get(
                    "employer_name", "Not available"
                ),

                "location": (
                    job.get("job_city")
                    or job.get("job_state")
                    or job.get("job_country")
                    or "Not specified"
                ),

                "employment_type": job.get(
                    "job_employment_type", "Not specified"
                ),

                "description": job.get(
                    "job_description", "Not available"
                )[:1000],

                "posted_date": job.get(
                    "job_posted_at_datetime_utc", "Not available"
                ),

                "apply_link": job.get(
                    "job_apply_link", "Not available"
                ),

                "job_id": job.get("job_id", "Not available")
            })

            return results


SYSTEM_PROMPT = """
You are a Skill-to-Career Mapping AI assistant.

Your job is to help students understand industry
skill demand and discover relevant job opportunities.

You have access to two tools:

1. skill_demand_tool:
   Research industry demand, salary insights,
   company requirements and career trends.

2. search_jobs:
   Find real job listings based on skills and location.

INSTRUCTIONS:

- Use skill_demand_tool to research industry demand.
- Use search_jobs to find actual job openings.
- Do not invent job listings or companies.
- Only show application links returned by the tool.
- Clearly mention when no jobs are found.
- Explain the required skills and experience.
- Highlight internship and entry-level opportunities.
- Answer follow-up questions using conversation history.
- If the user asks about a particular job,
  refer to the previously retrieved job listings.
- Present results in a clean, readable format.
- Include job title, company, location, employment type,
  description and application link.
"""


model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    api_key=GOOGLE_API_KEY,
)

checkpointer = InMemorySaver()
config = {"configurable": {"thread_id": "1"}}

agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[skill_demand_tool, search_jobs],
     checkpointer=checkpointer,
    debug=True,
    
)

user_query = """
What is the current industry demand for Generative AI?

Find 10 related job openings in India,
preferably suitable for freshers.

Include job title, company name, location,
employment type and direct application link.
"""
response = agent.invoke(
    {"messages": [{"role": "user", "content": user_query}]},
    config=config,
)

print(response["messages"][-1].content[0]["text"])

user_query = "Tell me more about the second job you showed"

response = agent.invoke(
    {"messages": [{"role": "user", "content": user_query}]},
    config=config,
)

print(response["messages"][-1].content[0]["text"])