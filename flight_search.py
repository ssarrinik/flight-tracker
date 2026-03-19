import requests
import os
from datetime import datetime, timedelta
import json

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self, iatacodes, sheet_data):
        self.sheet_data = sheet_data
        self.token = self._get_new_token()
        headers = {
            "Authorization": f"Bearer {self.token}"
        }
        for city in self.sheet_data["prices"]:
            if city["city"] in iatacodes:
                parameters = {
                    "keyword": city["city"].upper()
                }
                try:
                    response = requests.get(url=os.environ.get("ENV_AMADEUS_CITY_ENDPOINT"), params=parameters, headers=headers)
                    response.raise_for_status()
                    iatacode = response.json()["data"][0]["iataCode"]
                    city["iataCode"] = iatacode
                except requests.exceptions.RequestException as e:
                    print(f"Error fetching token: {e}")

    def checks_flight(self, city_from, city_to, is_direct=True):
        today = datetime.now()
        tomorrow = today + timedelta(days=1)
        after_6_months = today + timedelta(days=30*6)

        headers = {
           "Authorization": f"Bearer {self.token}",
        }

        params = {
            "originLocationCode": city_from,
            "destinationLocationCode": city_to,
            "departureDate": f"{tomorrow.strftime("%Y-%m-%d")}",
            "returnDate": f"{after_6_months.strftime("%Y-%m-%d")}",
            "adults": 1,
            "nonStop": f"{is_direct}",
            "currencyCode": "GBP",
            "max":10
        }

        print(f"Checking flights for {city_to}...")
        try:
            response = requests.get(url=os.environ.get("ENV_AMADEUS_ENDPOINT"), params=params, headers=headers)
            response.raise_for_status()
            flight_data = response.text
            flight_data = json.loads(flight_data)
            if not flight_data["data"] and is_direct:
                return -1
            else:
                return flight_data
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            return None



    def _get_new_token(self):
        headers = {
            "Content-Type": "application/x-www-form-urlencoded"
        }

        body = {
            "grant_type": "client_credentials",
            "client_id": os.environ.get("ENV_AMADEUS_API_KEY"),
            "client_secret": os.environ.get("ENV_AMADEUS_API")
        }

        try:
            response = requests.post(url=os.environ.get("ENV_AMADEUS_AUTH_SERVER"), data=body, headers=headers)
            response.raise_for_status()
            token = response.json()["access_token"]
            print(f"Access Token: {token}")
            return token
        except requests.exceptions.RequestException as e:
            print(f"Error fetching token: {e}")
            return None

