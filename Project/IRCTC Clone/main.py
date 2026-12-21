import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("IRCTC_API_KEY")


class IRCTC:
    def __init__(self):
        user_input = input("""How would you like to proceed?
              1. Enter 1 to check live train status
              2. Enter 2 to check PNR
              3. Enter 3 to check Train Scheduled
              """)

        if user_input == "1":
            print("Live Train Status")

        elif user_input == "2":
            print("PNR")

        else:
            self.train_Scheduled()

    def train_Scheduled(self):
        train_number = input("Enter the train number: ")

        self.fetch_data(train_number)

    def fetch_data(self, train_number):
        data = requests.get(
            f"https://api.indianrailapi.com/api/v2/TrainSchedule/apikey/{api_key}/TrainNumber/{train_number}"
        )

        data = data.json()
        print(f"The Train {data['trainName']} will go through the following station: ")
        for i in data["route"]:
            print(i["stationName"])


obj = IRCTC()
