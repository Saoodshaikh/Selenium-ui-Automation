import datetime
import json

# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


class TestUnityConnectData:
    port_number = "22"
    bill_name = "band_bill_automation"
    bill_allowed_usage = "2000"
    bill_cost = "200"
    bill_description = "All the neccessary data put in the fields"
    buy_description = "This is for Testing purpose Kindly ignore the email"
    filters = "Private"