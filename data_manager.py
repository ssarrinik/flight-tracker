import os
import requests


class DataManager:
    #This class is responsible for talking to the Google Sheet.

    def __init__(self):
        self.sheets_api_auth = os.environ.get("ENV_SHEETS_AUTH")
        self.sheets_api_endpoint = os.environ.get("ENV_SHEETS_ENDPOINT")
        self.sheets_headers = {
            "Authorization": self.sheets_api_auth
        }

        self.sheet_data = requests.get(url=self.sheets_api_endpoint, headers=self.sheets_headers).json()


    def update_iatacodes(self):
        iatacodes = []
        for row in self.sheet_data["prices"]:
            row_id_url = f"{self.sheets_api_endpoint}/{row["id"]}"
            json_data = {
                "price": {
                    "iataCode": row["iataCode"]
                }
            }
            iatacodes.append(row["iataCode"])
            response = requests.put(url=row_id_url, headers=self.sheets_headers, json=json_data)

        return iatacodes