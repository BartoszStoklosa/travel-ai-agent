from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from openai import AsyncOpenAI
from prompts import FLIGHT_AGENT_SYSTEM_PROMPT, FLIGTH_WEB_SEARCH_PROMPT
from nodes.intake_node import DaysRange, DaysTreshlodds
from app.state import FlightOption

from pydantic import BaseModel, Field
from typing import Optional
from langchain.tools import tool

class FlightSearchInput(BaseModel):
    origin: str = Field(..., description="City of origin")
    destination: str = Field(..., description="City of destination")
    stay_duration_days: DaysRange | DaysTreshlodds = Field(..., description="Number of days to stay at destination")

@tool(args_schema=FlightSearchInput, description="Search for flights between two cities back and forst so that duration of stay will match given")
async def search_flights(
    origin: str,
    destination: str,
    stay_duration_days:  DaysRange | DaysTreshlodds,
) -> dict:
    client = AsyncOpenAI()
    response = client.response.parse(
        model="gpt-5",
        reasoning={"effort": "medium"},
        input = [{"developer":FLIGTH_WEB_SEARCH_PROMPT}, {"origin": origin, "destination": destination, "stay_duration_days": stay_duration_days}],
        tools=[
            { 
                "type": "web_search", 
                "filters": { 
                    "allowed_domains": 
                        [
                            "skyscanner.net",
                            "kayak.com",
                            "expedia.com",
                            "google.com/flights",
                            "travelocity.com"
                        ]
                        }
            }
        ],
        tool_choice="web_search",
        response_format=FlightOption
    )
    return response.parsed_output

def create_flight_agent():
    llm = ChatOpenAI(model="gpt-4.1", temperature=0)

    agent = create_agent(
        tools=[search_flights],
        llm=llm,
        verbose=True,
        system_message=FLIGHT_AGENT_SYSTEM_PROMPT
    )
    return agent


async def flight_node(context):
    flight_agent = create_flight_agent()


    for city_trip in context["city_trips"]:
        city = city_trip.destination
        flight_response = await flight_agent.arun(
            FlightSearchInput(
                origin=context["trip_details"].home_city,
                destination=city,
                stay_duration_days=context["trip_details"].duration_days
            )
        )
        context["city_trips"]["flights"].append(flight_response)
    return context
