from dataclasses import dataclass, field
from datetime import datetime
from pydantic import BaseModel, Field
from typing import TypedDict, Optional, List, Dict, Any


class GraphSchema(TypedDict):
    user_input: str                      
    trip_details: Optional[Dict[str, Any]]


    validation_passed: bool
    retry_targets: List[str]


    final_answer: Optional[str]         


@dataclass
class DirectFlights(BaseModel):
    airline: str = Field(..., description="Airline name")
    flight_number: str = Field(..., description="Flight number")
    departure_city: str = Field(..., description="Departure city")
    arrival_city: str = Field(..., description="Arrival city")
    departure_time: datetime = Field(..., description="Departure datetime")
    arrival_time: datetime = Field(..., description="Arrival datetime")
    apromixed_price: str = Field(..., description="Approximate price")

@dataclass
class FlightOption(BaseModel):
    departure_city: str = Field(..., description="Departure city")
    arrival_city: str = Field(..., description="Arrival city")
    departure_date: datetime = Field(..., description="Departure date")
    return_date: datetime = Field(..., description="Return date")
    fligth_to: List[DirectFlights] = Field(default_factory=list, description="Fligth if direst flights if multifligths to departure city")
    fligth_from: List[DirectFlights] = Field(default_factory=list, description="Fligth if direst flights if multifligths baclk from arrival city")


@dataclass
class AccommodationOption(BaseModel):
    name: str = Field(..., description="Accommodation name")
    price_per_night: str = Field(..., description="Price per night")
    location: str = Field(..., description="Location / address")
    link: str = Field(..., description="Booking link or reference")

@dataclass
class ActivityOption(BaseModel):
    name: str = Field(..., description="Activity name")
    description: str = Field(..., description="Short activity description")
    price: str = Field(..., description="Price or cost info")
    link: Optional[str] = Field(None, description="Optional booking or info link")
        
@dataclass
class DayItinerary(BaseModel):
    day_number: int = Field(..., description="Day index/number within itinerary")
    activities: List[ActivityOption] = Field(default_factory=list, description="Activities scheduled for the day")

@dataclass
class CityTrip(BaseModel):
    destination: Optional[str] = Field(None, description="Trip destination city")
    duration_days: Optional[int] = Field(None, description="Planned trip duration in days")
    flights: Optional[List[FlightOption]] = Field(default_factory=list, description="Collected flight options")
    accommodations: Optional[List[AccommodationOption]] = Field(default_factory=list, description="Collected accommodation options")
    day_itinerary: Optional[List[DayItinerary]] = Field(None, description="Serialized or summarized day itinerary")