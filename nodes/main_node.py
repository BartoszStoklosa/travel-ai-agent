class MainAgent:
    def __init__(self):
        self.name = "Main Travel Agent"
        self.description = "Zarządza planowaniem podróży, w tym rezerwacją lotów, hoteli i tworzeniem planów podróży."
        self.tasks = [
            "Znajdź loty",
            "Znajdź hotele",
            "Zaplanuj plan podróży"
        ]

async def main_node(context):
    context["hotel_task"] = "Znajdź nocleg w Paryżu do 400 zł"
    context["flight_task"] = "Znajdź lot do Paryża"
    context["itinerary_task"] = "Zaplanuj 3-dniowy pobyt"
    return context

