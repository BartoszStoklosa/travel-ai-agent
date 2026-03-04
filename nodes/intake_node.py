from wsgiref.validate import validator
from app.config import Config, load_config, load_config
from app.state import CityTrip  


from typing import Optional
from pydantic import BaseModel, field_validator, Field
from enums.country import Country
from langchain.agents.structured_output import ToolStrategy
from langchain.agents import create_agent
from prompts import FIRST_CONTACT_SYSTEM_PROMPT


class DaysTreshlodds(BaseModel):
    days: int = Field(..., description="Number of days")
    threshold: int = Field(..., description="Threshold value for decision logic")

    @field_validator('days', 'threshold', mode='before')
    @classmethod
    def validate(cls, v):
        return v


class DaysRange(BaseModel):
    min_days: int = Field(..., description="Minimum number of days")
    max_days: int = Field(..., description="Maximum number of days")

    @field_validator('min_days', 'max_days', mode='before')
    @classmethod
    def validate_days_range(cls, v):
        return v


class TripDetails(BaseModel):
    user_instructions: Optional[str] = Field(None, description="Optional free-form user instructions")
    home_city: str = Field(..., description="User's home country")
    cities: list[str] = Field(..., description="List of destination countries")
    duration_days: DaysRange | DaysTreshlodds = Field(..., description="Either a days range or threshold structure")
    participants: int = Field(..., description="Number of participants in the trip")
    interests: list[str] = Field(..., description="List of user interests, e.g., museums, hiking")
    additional_preferences: Optional[str] = Field(None, description="Any additional preferences or constraints")

    @field_validator("cities")
    def max_3_cities(cls, v):
        if len(v) > 3:
            raise ValueError("You can specify at most 3 cities")
        return v


async def intake_node(context):
    config = load_config()
    agent = create_agent(
        model=config.MODEL_NAME,
        system_prompt=FIRST_CONTACT_SYSTEM_PROMPT,
        response_format=ToolStrategy(TripDetails)
    )

    user_input = context['user_input']
    conversation_config = {"configurable": {"thread_id": config.USER_ID}}

    i = 0
    while True:
        response = agent.invoke({
            "messages": [{"role": "user", "content": user_input}],
            "config": conversation_config,
        })

        breakpoint()
        data = response["structured_response"].model_dump()
        missing = [k for k, v in data.items() if v is None]
        if not missing:
            break
        elif i >= config.MAX_ITERATIONS:
            raise ValueError(f"Intake node: max iterations {config.MAX_ITERATIONS} reached with missing fields: {missing}")
        i += 1
    context["trip_details"] = response
    context["city_trips"] = [CityTrip(
        destination=city,) for city in response["cities"]]
    return context


def get_first_question_prompt() -> str:
    message = (
        "So tell me where do you want to go, how many days and how big is your group?\n"
        + "What kind of things you would like to see museums and art galleries or some trips?\n"
        + "Do you have any special preferences or requirements for example to make it cheep or if you dont like some specific thing?\n"
        + "More details you will provide better answer you will get.\n"
    )
    return message