import datetime
import json

# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


class TestMaintenanceData:
    name = "test_maintenance"
    description = "Test Maintenance module"
    start_date = "2/21/2025"
    hour = "12"
    minute = "23"
    end_date = "3/21/2025"
    enter_keyword = "test_maintenance"


