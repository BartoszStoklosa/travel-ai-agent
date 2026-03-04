from langchain_openai import ChatOpenAI
from prompts import SYNCHRONIZER_SUMMARY_SYSTEM_PROMPT
from app.state import CityTrip
from nodes.intake_node import TripDetails
import asyncio

async def synthesizer_node(context, stream_handler=None):
    """
    Generate a narrative trip summary string from all collected trip data.
    
    If `stream_handler` is provided, it will be called with chunks of text for streaming.
    """
    llm = ChatOpenAI(model="gpt-4.1", temperature=0, streaming=stream_handler is not None)
    
    # Przygotowanie danych wejściowych w formie "kompaktowego stringa"
    trip_summary_input = f"""
Trip Details:
{context.get('trip_details')}

City Trips:
"""
    for city_trip in context["city_trips"]:
        trip_summary_input += f"""
City: {city_trip.destination}
Flights: {city_trip.flights}
Accommodations: {city_trip.accommodations}
Day Itinerary: {city_trip.day_itinerary}
"""
    
    # Streaming
    if stream_handler:
        async for chunk in llm.stream([{"role": "user", "content": SYNCHRONIZER_SUMMARY_SYSTEM_PROMPT + trip_summary_input}]):
            stream_handler(chunk)
        summary_text = "[STREAM COMPLETE]"
    else:
        response = await llm.agenerate([{"role": "user", "content": SYNCHRONIZER_SUMMARY_SYSTEM_PROMPT + trip_summary_input}])
        summary_text = response.generations[0][0].text
    
    context["trip_summary_text"] = summary_text
    return context
