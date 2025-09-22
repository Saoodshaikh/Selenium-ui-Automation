import time

from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


class DatacentrePage(BasePage):
    organisation_name = (By.XPATH, "//span[@class='text-primary']")
    private_cloud_page = (By.XPATH, "//a[@class='nav-link'][normalize-space()='Private Cloud']")
    datacentre_menu = (By.XPATH, "//div[@placement='bottom right']")
    add_datacentre_button= (By.XPATH, "//a[normalize-space()='Add']")
    datacentre_name = (By.XPATH, "//input[@id='name']")
    datacentre_location = (By.XPATH, "//input[@id='location']")
    click_submit = (By.XPATH, "//button[normalize-space()='Submit']")

    data_centre_list_name = (By.XPATH, "//*[contains(text(),'AutomationDatacentre')]")
    add_cabinet_button = (By.XPATH, "//button[@class='btn btn-pill btn-sm btn-warning font-500']")
    cabinet_name = (By.XPATH, "//input[@id='name']")
    cabinet_size = (By.XPATH, "//input[@id='size']")
    cabinet_model = (By.XPATH, "//input[@id='model']")
    cabinet_renewal = (By.XPATH, "//select[@id='renewal']")
    cabinet_cost = (By.XPATH, "//input[@id='cost']")
    enter_tag = (By.XPATH, "//input[@placeholder='Enter a new tag']")
    cabinet_list_name = (By.XPATH, "//*[contains(text(),'AutomationCab')]")
    cancel_button = (By.XPATH, "//i[@class='fas fa-times']")

    # Adding Cabinet Panel Locator
    manage_panel_icon = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-cog font-sm ml-1']")
    add_panel_button = (By.XPATH, "//button[normalize-space()='Add']")
    device_category = (By.XPATH, "//select[@id='panel_type']")
    panel_name = (By.XPATH, "//input[@id='name']")
    panel_position = (By.XPATH, "//input[@id='position']")
    panel_size = (By.XPATH, "//input[@id='size']")
    save_button = (By.XPATH, "//i[@class='fas fa-save fa-2x']")
    edit_panel = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-pencil-alt font-sm ml-1 ng-star-inserted']")
    created_panel = (By.XPATH, "//*[contains(text(),'AutomationPanel')]")

    edited_panel = (By.XPATH, "//*[contains(text(),'AutomationPanelEdit')]")

    delete_panel_button = (By.XPATH, "//tbody/tr[1]/td[5]/button[2]")
    cancel_delete = (By.XPATH, "//button[normalize-space()='No']")
    confirm_delete = (By.XPATH, "//button[normalize-space()='Yes']")
    message_alert = (By.XPATH, "//div[@role='alert']")
    cancel_panel_button = (By.XPATH, "//i[@class='fas fa-times']")
    cancel_pop_up = (By.XPATH, "//span[@aria-hidden='true']")
    cancel_alert_notification = (By.XPATH, "//button[normalize-space()='Cancel']")
    pdu_list_page = (By.XPATH, "//span[@class='ml-1 font-lg']")

    # Create Support Ticket Locator

    create_ticket_button = (By.XPATH, "//button[@tooltip='Manage by creating support ticket']")
    create_support_ticket_button_2 = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-ticket-alt font-sm ml-1']")
    write_description = (By.XPATH, "//textarea[@id='description']")
    select_priority = (By.XPATH, "//select[@id='priority']")
    select_service = (By.XPATH, "//select[@id='service']")
    submit_ticket_button = (By.XPATH, "//button[normalize-space()='Create Ticket']")

    # Edit/Delete Data_centre and Cabinet Locator

    edit_data_centre = (By.XPATH, "//a[normalize-space()='Edit']")
    edit_cabinet = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-pencil-alt font-sm ml-1']")
    delete_cabinet = (By.XPATH, "//button[@tooltip='Delete Cabinet']")
    delete_data_centre = (By.XPATH, "//a[normalize-space()='Delete']")
    confirm_delete_dc = (By.XPATH, "//button[normalize-space()='Yes']")
    search_cabinet_keyword = (By.XPATH, "//input[@id='prependedInput']")

    # Add Pdu Page Locator

    pdu_page = (By.XPATH, "//a[normalize-space()='PDUs']")
    add_pdu_button = (By.XPATH, "//button[@class='btn btn-pill btn-sm btn-warning font-500']")
    pdu_name = (By.XPATH, "//input[@id='name']")
    pdu_manufacturer = (By.XPATH, "//select[@id='manufacturerid']")
    pdu_model = (By.XPATH, "//select[@id='modelid']")
    pdu_type = (By.XPATH, "//select[@id='pdu_type']")
    power_circuit = (By.XPATH, "//select[@id='power_circuitid']")
    pdu_socket= (By.XPATH, "//input[@id='sockets']")
    select_cabinet = (By.XPATH, "//select[@id='cabinetid']")
    pdu_size = (By.XPATH, "//input[@id='size']")
    select_collector = (By.XPATH, "//select[@id='collectoruuid']")
    management_ip = (By.XPATH, "//input[@id='management_ip']")
    pdu_submit_button = (By.XPATH, "//button[normalize-space()='Submit']")

    # Edit/Delete PDU Locator

    pdu_list_name = (By.XPATH, "//*[contains(text(),'AutomationPDU')]")
    edit_pdu_from_details_page = (By.XPATH, "(//button[@class='action-icons fas fa-pencil-alt font-sm pull-right mb-0 ml-1'])[1]")
    update_button = (By.XPATH, "//button[normalize-space()='Update']")
    refresh_button = (By.XPATH, "//button[@class='btn btn-pill btn-warning pull-right btn-sm ml-2']")

    back_button = (By.XPATH, "//li[@class='nav-item pt-1 float-right text-warning']")
    scroll_up_page = (By.TAG_NAME, 'body')

    pdu_info_icon = (By.XPATH, "//button[@tooltip='PDU Info']")
    close_pdu_info = (By.XPATH, "//button[normalize-space()='Close']")
    pdu_name_in_info_page = (By.XPATH, "//td[contains(text(),'AutomationPDU')]")

    configure_socket_mapping = (By.XPATH, "//button[@tooltip='Configure Socket Mappings']")
    cancel_socket_mapping = (By.XPATH, "//button[normalize-space()='Close']")

    more_option_menu = (By.XPATH, "//button[@id='button-container']")
    alert_notification_button = (By.XPATH, "//button[@class='action-icons mt-2 mb-1 fas fa-bell font-sm']")
    enbale_disable_alert = (By.XPATH, "//span[@class='toggle-label']")
    disbale_notification = (By.XPATH, "//button[normalize-space()='Disable']")
    enable_notification = (By.XPATH, "//button[normalize-space()='Enable']")
    type_username_or_email = (By.XPATH, "//input[@id='input']")
    enable_alert_notification = (By.XPATH, "//span[contains(text(), 'Enabled Alert Notification')]")
    disable_alert_notification = (By.XPATH, "//span[contains(text(), 'Disable Alerts Notification')]")
    cancel_alert_modal = (By.XPATH, "//i[@class='fas fa-times']")


    configure_monitoring = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-chart-line font-sm ml-1']")
    connection_type = (By.XPATH, "//select[@id='connection_type']")
    snmp_ip = (By.XPATH, "//input[@id='ip_address']")
    snmp_protocol_version = (By.XPATH, "//select[@id='snmp_version']")
    snmp_string = (By.XPATH, "//input[@id='snmp_community']")
    select_template = (By.XPATH, "//button[@class='action-icons fas fa-plus']")
    selected_templates = (By.XPATH, "//span[normalize-space()='Unity_Dell_Baremetal_Windows_OS_SNMP']")
    click_page = (By.XPATH, "//div[@class='card-body pb-5']")
    activate_monitoring = (By.XPATH, "//button[normalize-space()='Activate Monitoring']")
    pdu_statistics = (By.XPATH, "//button[@routerlinkactive='text-success']")

    monitoring_page = (By.XPATH, "//a[normalize-space()='Configuration']")
    disable_monitoring = (By.XPATH, "//button[normalize-space()='Disable']")
    enable_monitoring = (By.XPATH, "//button[normalize-space()='Enable']")
    delete_monitoring = (By.XPATH, "//button[normalize-space()='Delete']")

    edit_pdu = (By.XPATH, "//button[@class='action-icons mt-1 mb-1 fas fa-pencil-alt font-sm']")
    delete_pdu = (By.XPATH, "//button[@class='action-icons mt-1 mb-2 far fa-trash-alt font-sm']")

    custom_vm_search = (By.XPATH, "//input[@id='prependedInput']")
    template_snmp = (By.XPATH, "//span[normalize-space()='Unity_Windows_OS_SNMP']")

    success_message = (By.XPATH, "//div[@role='alert' and contains(@class, 'alert-success')]")
    created_vm = (By.XPATH, "//*[contains(text(),'CustomVM')]")

    def __init__(self, driver):
        super().__init__(driver)

    def verify_organisation_name(self):
        return self.find(*self.organisation_name)

    def verify_add_cabinet_button(self):
        return self.find(*self.add_cabinet_button)

    def click_datacentre_menu_icon(self):
        self.click(self.datacentre_menu)

    def click_add_datacentre_button(self):
        self.click(self.add_datacentre_button)

    def click_datacentre_name(self):
        self.click(self.datacentre_name)

    def enter_datacentre_name(self, datacentre_name):
        self.set(self.datacentre_name, datacentre_name)

    def click_datacentre_location(self):
        self.click(self.datacentre_location)

    def enter_datacentre_location(self, datacentre_location):
        self.set(self.datacentre_location, datacentre_location)

    def click_submit_button(self):
        self.click(self.click_submit)

    def click_add_cabinet(self):
        self.click(self.add_cabinet_button)

    def click_cabinet_name(self):
        self.click(self.cabinet_name)

    def enter_cabinet_name(self, cabinet_name):
        self.set(self.cabinet_name, cabinet_name)

    def click_cabinet_size(self):
        self.click(self.cabinet_size)

    def enter_cabinet_size(self, cabinet_size):
        self.set(self.cabinet_size, cabinet_size)

    def click_cabinet_model(self):
        self.click(self.cabinet_model)

    def enter_cabinet_model(self, cabinet_model):
        self.set(self.cabinet_model, cabinet_model)

    def click_cabinet_renewal_dropdown(self):
        self.click(self.cabinet_renewal)

    def click_cabinet_cost(self):
        self.click(self.cabinet_cost)

    def enter_cabinet_cost(self, cabinet_cost):
        self.set(self.cabinet_cost, cabinet_cost)

    def click_on_tag(self):
        self.click(self.enter_tag)

    def enter_cabinet_tag(self, enter_tag):
        self.set(self.enter_tag, enter_tag)

    def verify_cabinet_list_page(self):
        return self.find(*self.cabinet_list_name)

    def click_on_created_cabinet(self):
        self.click(self.cabinet_list_name)

    def click_data_centre_list(self):
        self.click(self.data_centre_list_name)

    def click_manage_panel_icon(self):
        self.click(self.manage_panel_icon)

    def click_add_panel_button(self):
        self.click(self.add_panel_button)

    def click_device_category_dropdown(self):
        self.click(self.device_category)

    def click_panel_name(self):
        self.click(self.panel_name)

    def enter_panel_name(self, panel_name):
        self.set(self.panel_name, panel_name)

    def click_panel_position(self):
        self.click(self.panel_position)

    def enter_panel_position(self, panel_position):
        self.set(self.panel_position, panel_position)

    def click_panel_size(self):
        self.click(self.panel_size)

    def enter_panel_size(self, panel_size):
        self.set(self.panel_size, panel_size)

    def click_save_button(self):
        self.click(self.save_button)

    def verify_created_panel_by_name(self):
        return self.find(*self.created_panel)

    def click_cancel_button(self):
        self.click(self.cancel_button)

    def click_edit_button(self):
        self.click(self.edit_panel)

    def verify_edited_panel_name(self):
        return self.find(*self.edited_panel)

    def click_delete_panel_button(self):
        self.click(self.delete_panel_button)

    def click_cancel_delete_panel(self):
        self.click(self.cancel_delete)

    def click_confirm_delete(self):
        self.click(self.confirm_delete)

    def verify_delete_pop_up_message(self):
        return self.find(*self.message_alert)

    def verify_success_pop_up_message(self):
        return self.find(*self.message_alert)

    def click_cancel_manage_panel(self):
        self.click(self.cancel_panel_button)

    def click_create_ticket_button(self):
        self.click(self.create_ticket_button)

    def click_write_description(self):
        self.click(self.write_description)

    def enter_write_description(self, write_description):
        self.set(self.write_description, write_description)

    def click_add_ticket_button(self):
        self.click(self.submit_ticket_button)

    def edit_data_centres(self):
        self.click(self.edit_data_centre)

    def edit_cabinet_data(self):
        self.click(self.edit_cabinet)

    def delete_cabinet_data(self):
        self.click(self.delete_cabinet)

    def delete_data_centre_data(self):
        self.click(self.delete_data_centre)

    def click_search_cabinet_keyword(self):
        self.click(self.search_cabinet_keyword)

    def enter_search_cabinet_keyword(self, search_cabinet_keyword):
        self.set(self.search_cabinet_keyword, search_cabinet_keyword)

    def click_pdu_page(self):
        self.click(self.pdu_page)

    def click_add_pdu_button(self):
        self.click(self.add_pdu_button)

    def click_pdu_name(self):
        self.click(self.pdu_name)

    def enter_pdu_name(self, pdu_name):
        self.set(self.pdu_name, pdu_name)

    def select_manufacturer_dropdown(self):
        self.click(self.pdu_manufacturer)

    def select_pdu_model_dropdown(self):
        self.click(self.pdu_model)

    def select_pdu_type_dropdown(self):
        self.click(self.pdu_type)

    def select_pdu_power_circuit_dropdown(self):
        self.click(self.power_circuit)

    def click_pdu_sockets(self):
        self.click(self.pdu_socket)

    def enter_pdu_socket(self, pdu_socket):
        self.set(self.pdu_socket, pdu_socket)

    def select_cabinet_dropdown(self):
        self.click(self.select_cabinet)

    def click_management_ip(self):
        self.click(self.management_ip)

    def enter_management_ip(self, management_ip):
        self.set(self.management_ip, management_ip)

    def click_pdu_size(self):
        self.click(self.pdu_size)

    def enter_pdu_size(self, pdu_size):
        self.set(self.pdu_size, pdu_size)

    def select_pdu_collector(self):
        self.click(self.select_collector)

    def click_pdu_submit_button(self):
        self.click(self.pdu_submit_button)

    def verify_created_pdu_list(self):
        return self.find(*self.pdu_list_name)

    def click_on_created_pdu(self):
        self.click(self.pdu_list_name)

    def click_update_icon(self):
        self.click(self.edit_pdu_from_details_page)

    def click_update_button(self):
        self.click(self.update_button)

    def click_refresh_button(self):
        self.click(self.refresh_button)

    def click_back_button(self):
        self.click(self.back_button)

    def make_scroll_up_page(self):
        self.find(*self.scroll_up_page)
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

    def make_scroll_down_page(self):
        self.find(*self.scroll_up_page)
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

    def click_pdu_info_button(self):
        self.click(self.pdu_info_icon)

    def close_pdu_info_button(self):
        self.click(self.close_pdu_info)

    def verify_pdu_info_name(self):
        return self.find(*self.pdu_name_in_info_page)

    def click_configure_socket_mapping(self):
        self.click(self.configure_socket_mapping)

    def click_close_configure_socket(self):
        self.click(self.cancel_socket_mapping)

    def click_more_action_icon(self):
        self.click(self.more_option_menu)

    def click_alert_notification_button(self):
        self.click(self.alert_notification_button)

    def click_enable_notification(self):
        self.click(self.enable_notification)

    def click_disable_notification(self):
        self.click(self.disbale_notification)

    def click_enable_disable_switch(self):
        self.click(self.enbale_disable_alert)

    def get_enable_notification_alert(self):
        return self.find(*self.enable_alert_notification)

    def get_disable_notification_alert(self):
        return self.find(*self.disable_alert_notification)

    def click_type_username_or_email(self):
        self.click(self.type_username_or_email)

    def enter_username_or_email(self, type_username_or_email):
        self.set(self.type_username_or_email, type_username_or_email)

    def click_cancel_modal_icon(self):
        self.click(self.cancel_alert_modal)

    def click_search_keyword_pdu(self):
        self.click(self.search_cabinet_keyword)

    def enter_search_keyword_pdu(self, search_cabinet_keyword):
        self.set(self.search_cabinet_keyword, search_cabinet_keyword)

    def click_configure_monitoring(self):
        self.click(self.configure_monitoring)

    def click_connection_type(self):
        self.click(self.connection_type)

    def click_snmp_ip(self):
        self.click(self.snmp_ip)

    def enter_snmp_ip(self, snmp_ip):
        self.set(self.snmp_ip, snmp_ip)

    def click_snmp_protocol_version(self):
        self.click(self.snmp_protocol_version)

    def click_templates(self):
        self.click(self.select_template)

    def select_templates(self):
        self.click(self.selected_templates)

    def click_on_page(self):
        self.click(self.click_page)

    def click_activated_monitoring(self):
        self.click(self.activate_monitoring)

    def click_snmp_string(self):
        self.click(self.snmp_string)

    def enter_snmp_string(self, snmp_string):
        self.set(self.snmp_string, snmp_string)

    def click_pdu_statistics(self):
        self.click(self.pdu_statistics)

    def click_monitoring_page(self):
        self.click(self.monitoring_page)

    def click_disable_monitoring(self):
        self.click(self.disable_monitoring)

    def click_enable_monitoring(self):
        self.click(self.enable_monitoring)

    def click_delete_monitoring(self):
        self.click(self.delete_monitoring)

    def get_enable_monitoring(self):
        return self.find(self.enable_monitoring)

    def get_disable_monitoring(self):
        return self.find(self.disable_monitoring)

    def click_update_pdu(self):
        self.click(self.edit_pdu)

    def click_destroy_pdu(self):
        self.click(self.delete_pdu)

    def refresh(self):
        pass

    def click_template_search(self):
        self.click(self.custom_vm_search)

    def enter_snmp_template(self, custom_vm_search):
        self.set(self.custom_vm_search, custom_vm_search)

    def click_snmp_template(self):
        self.click(self.template_snmp)

    def click_create_support_ticket_2(self):
        self.click(self.create_support_ticket_button_2)

    def verify_success_message(self):
        return self.find(*self.success_message)

    def click_cancel_notification_alert(self):
        self.click(self.cancel_alert_notification)

    def verify_pdu_list_page(self):
        self.find(*self.pdu_list_page)

    def click_cancel_pop_up(self):
        self.click(self.cancel_pop_up)

    def click_data_list_name(self):
        self.click(self.data_centre_list_name)

    def click_private_cloud_page(self):
        self.click(self.private_cloud_page)

    def verify_created_vm(self):
        self.find(*self.created_vm)

    def clic_created_vm(self):
        self.click(self.created_vm)

    def click_search_keyword_vm(self):
        self.click(self.custom_vm_search)

    def enter_created_vm_name(self, custom_vm_search):
        self.set(self.custom_vm_search, custom_vm_search)







