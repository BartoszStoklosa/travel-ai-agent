from langgraph.graph import StateGraph
from app.state import GraphSchema
import asyncio
from langgraph.constants import START, END

from nodes.main_node import main_node
from nodes.flight_node import flight_node
from nodes.hotel_node import hotel_node
from nodes.itinerary_node import itinerary_node
from nodes.critic_node import critic_node
from nodes.retry_node import retry_node
from nodes.synthesizer_node import synthesizer_node
from nodes.intake_node import intake_node



def build_graph() -> StateGraph:
    graph = StateGraph(state_schema=GraphSchema)

    graph.add_node("main", main_node)
    graph.add_node("flight", flight_node)
    graph.add_node("hotel", hotel_node)
    graph.add_node("itinerary", itinerary_node)
    graph.add_node("critic", critic_node)
    graph.add_node("retry", retry_node)
    graph.add_node("synth", synthesizer_node)
    graph.add_node("intake", intake_node)
    


    graph.add_edge(START, "intake")

    graph.add_edge("intake", "main")

    graph.add_edge("main", "flight")
    graph.add_edge("main", "hotel")
    graph.add_edge("main", "itinerary")

    graph.add_edge("flight", "critic")
    graph.add_edge("hotel", "critic")
    graph.add_edge("itinerary", "critic")

    graph.add_conditional_edges("critic", lambda ctx: ctx.get("validation_passed", False), {True: "synth", False: "main"})

    graph.add_edge("synth", END)

    return graph.compile()
