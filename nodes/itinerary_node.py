from langchain_openai import ChatOpenAI
from prompts import ITINERARY_AGENT_SYSTEM_PROMPT
from app.state import DayItinerary, CityTrip
from nodes.intake_node import TripDetails
import json

async def generate_itinerary_simple(city_trip: CityTrip, trip_details: TripDetails) -> list[DayItinerary]:
    llm = ChatOpenAI(model="gpt-4.1", temperature=0)
    
    prompt = ITINERARY_AGENT_SYSTEM_PROMPT + f"""
City Trip Info:
Destination: {city_trip.destination}
Duration (days): {city_trip.duration_days}
Flights: {city_trip.flights}
Accommodations: {city_trip.accommodations}
User Interests: {trip_details.interests}
Additional Preferences: {trip_details.additional_preferences}
"""
    
    response = await llm.agenerate([{"role": "user", "content": prompt}])
    itinerary_json = response.generations[0][0].text
    itinerary_data = json.loads(itinerary_json)
    
    return [DayItinerary(**day) for day in itinerary_data]

# Node:
async def itinerary_node(context):
    for city_trip in context["city_trips"]:
        day_itinerary = await generate_itinerary_simple(
            city_trip=city_trip,
            trip_details=context["trip_details"]
        )
        city_trip.day_itinerary = day_itinerary
    return context
