from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from openai import AsyncOpenAI
from prompts import HOTEL_AGENT_SYSTEM_PROMPT, HOTEL_WEB_SEARCH_PROMPT
from nodes.intake_node import DaysRange, DaysTreshlodds
from app.state import AccommodationOption

from pydantic import BaseModel, Field
from typing import Optional
from langchain.tools import tool

class HotelSearchInput(BaseModel):
    destination: str = Field(..., description="City of destination")
    stay_duration_days: DaysRange | DaysTreshlodds = Field(..., description="Number of days to stay at destination")
    participants: int = Field(..., description="Number of guests")
    additional_preferences: Optional[str] = Field(None, description="Optional preferences, e.g., pool, breakfast included")

@tool(args_schema=HotelSearchInput, description="Search for accommodations in a city for given number of days and guests")
async def search_hotels(
    destination: str,
    stay_duration_days: DaysRange | DaysTreshlodds,
    participants: int,
    additional_preferences: Optional[str] = None
) -> dict:
    client = AsyncOpenAI()
    response = client.response.parse(
        model="gpt-5",
        reasoning={"effort": "medium"},
        input=[
            {"developer": HOTEL_WEB_SEARCH_PROMPT},
            {
                "destination": destination,
                "stay_duration_days": stay_duration_days,
                "participants": participants,
                "additional_preferences": additional_preferences
            }
        ],
        tools=[
            { 
                "type": "web_search", 
                "filters": { 
                    "allowed_domains": [
                        "booking.com",
                        "hotels.com",
                        "airbnb.com",
                        "expedia.com"
                    ]
                }
            }
        ],
        tool_choice="web_search",
        response_format=AccommodationOption
    )
    return response.parsed_output

def create_hotel_agent():
    llm = ChatOpenAI(model="gpt-4.1", temperature=0)

    agent = create_agent(
        tools=[search_hotels],
        llm=llm,
        verbose=True,
        system_message=HOTEL_AGENT_SYSTEM_PROMPT
    )
    return agent

async def hotel_node(context):
    hotel_agent = create_hotel_agent()

    for city_trip in context["city_trips"]:
        city = city_trip.destination
        hotel_response = await hotel_agent.arun(
            HotelSearchInput(
                destination=city,
                stay_duration_days=context["trip_details"].duration_days,
                participants=context["trip_details"].participants,
                additional_preferences=context["trip_details"].additional_preferences
            )
        )
        context["city_trips"]["accommodations"].append(hotel_response)
    return context
