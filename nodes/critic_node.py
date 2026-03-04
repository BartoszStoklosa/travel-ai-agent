from langchain_openai import ChatOpenAI
from prompts import CRITIC_AGENT_SYSTEM_PROMPT
from app.state import CityTrip
from nodes.intake_node import TripDetails
import json

import json

async def critic_node(context):
    """
    Validate the trip context and set approval boolean based on LLM opinion.
    """
    llm = ChatOpenAI(model="gpt-4.1", temperature=0)
    
    prompt = CRITIC_AGENT_SYSTEM_PROMPT + f"""
Context to validate:
Trip Details: {context.get('trip_details')}
City Trips: {context.get('city_trips')}
"""
    response = await llm.agenerate([{"role": "user", "content": prompt}])
    critic_output = response.generations[0][0].text
    
    # Parsowanie JSON zwracanego przez LLM
    try:
        result = json.loads(critic_output)
    except Exception as e:
        result = {
            "approval": False,
            "missing_fields": ["Failed to parse critic output"],
            "inconsistencies": [str(e)],
            "summary": "Unable to parse critic response"
        }
    
    # Ustawienie flagi validation_passed zgodnie z approval LLM
    context["critic_review"] = result
    context["validation_passed"] = result.get("approval", False)
    
    return context


