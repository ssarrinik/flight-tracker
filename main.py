import os
from flight_data import FlightData
from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager


data_manager = DataManager()
void_iatacodes = [city["city"] for city in data_manager.sheet_data["prices"] if len(city["iataCode"]) == 0]
flight_search = FlightSearch(void_iatacodes, data_manager.sheet_data)
data_manager.sheet_data = flight_search.sheet_data
iatacodes = data_manager.update_iatacodes()

flightdata = FlightData()

for count, iatacode in enumerate(iatacodes):

    data = flight_search.checks_flight("LON", iatacode, is_direct=True)

    if data == -1:
        data = flight_search.checks_flight("LON", iatacode, is_direct=False)
    cost = flightdata.find_cheapest_flight(data)

    if cost < float(data_manager.sheet_data["prices"][count]["lowestPrice"]):

        notify = NotificationManager(price=flightdata.price,
                                     departure_airport_code=flightdata.departure_code,
                                     arrival_airport_code=flightdata.destination_code,
                                     outbound_date=flightdata.out_date,
                                     inbound_date=flightdata.inbound_date)
        notify.send_mail(os.environ.get("ENV_RECEIVER_GMAIL"))








