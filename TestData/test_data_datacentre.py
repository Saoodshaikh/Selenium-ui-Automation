import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")
class TestDataDatacentre:
    datacentre_name = "AutomationDatacentre" + formatted_date
    datacentre_location = "Mumbai"

    cabinet_name = "AutomationCab" + formatted_date
    cabinet_size = 50
    max_cab_size = 72
    model_name = "CAB"
    cabinet_cost = 50
    enter_tag = "AutomationTest"
    panel_name = "AutomationPanel" + formatted_date
    panel_position = 0
    panel_size = 1

    edit_panel_name = "AutomationPanelEdit" + formatted_date

    write_description = " This is for Automation Testing Purpose, Kindly please ignore the email"
    planned_start_date = "5/25/2024, 12:00 AM"
    planned_end_date = "6/22/2024, 12:00 AM"
    test_plan = "Test should be happen on weekend"
    implementation_plan = "Implementation plan will be start as above date defined "
    backoutpplan = "We wanted to introduced a new back cabinet view"
    communication_plan = "Communication should be held directly with support team"

    edit_data_centre_name = "AutomationDatacentres" + formatted_date
    edit_cabinet_data = "AutomationCab" + formatted_date

    search_cabinet_name = "AutomationCab"

    # PDU data defines below
    pdu_name = "AutomationPDU" + formatted_date
    pdu_socket_number = 2
    pdu_size = 1
    management_ip = "207.7.137.4"

    update_pdu_name = "AutomationPDU" + formatted_date

    username_for_alert = "Saud Shaikh"
    search_pdu_by_name = "AutomationPDU"

    snmp_ip = "10.192.10.34"
    snmp_string = "ul4ever"

    edit_pdu_name = "AutomationPDU" + formatted_date

    custom_vm_snmp_string = "ul4ever"
    snmp_template = "windows"


