from app.config import load_config
import asyncio
from nodes.build_graph import build_graph
from app.state import GraphSchema

from nodes.intake_node import get_first_question_prompt
from db import init_db


async def main():
    
    config = load_config()
    
    init_db()
    graph = build_graph()
    
    user_input = input(get_first_question_prompt())

    initial_state: GraphSchema = {
        "user_input": user_input,
        "trip_details": None,

        "flight_result": None,
        "hotel_result": None,
        "itinerary_result": None,

        "validation_passed": False,
        "retry_targets": [],

        "final_answer": None,
    }
    
    result = await graph.ainvoke(
        input=initial_state,
        configurable={"thread_id": config.USER_ID})

    print("\n✅ FINAL ANSWER\n")
    print(result["final_answer"])


if __name__ == "__main__":
    asyncio.run(main())
