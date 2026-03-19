class FlightData:
    def __init__(self, price=float("inf"), departure_code="N/A", destination_code="N/A", out_date="N/A", return_date="N/A", outbound_date = "N/A", is_direct=True):
        self.price = price
        self.departure_code = departure_code
        self.destination_code = destination_code
        self.out_date = out_date
        self.return_date = return_date
        self.inbound_date = outbound_date
        self.is_direct = is_direct

    def find_cheapest_flight(self, data_flights):

        if data_flights:
            return None

        cheap_flight = 35000
        self.price = 35000

        for flight in data_flights["data"]:
            grand_total = float(flight["price"]["grandTotal"])
            if grand_total < cheap_flight:
                self.price = grand_total
                self.out_date = flight["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0]
                self.return_date = flight["itineraries"][1]["segments"][-1]["arrival"]["at"].split("T")[0]
                self.departure_code = flight["itineraries"][0]["segments"][0]["departure"]["iataCode"]
                self.destination_code = flight["itineraries"][0]["segments"][-1]["arrival"]["iataCode"]
                self.inbound_date = flight["lastTicketingDate"]
                cheap_flight = self.price
                print(f"Total: £{cheap_flight}")

        return cheap_flight
