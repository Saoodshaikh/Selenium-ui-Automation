import time
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")
from selenium.common import InvalidElementStateException, ElementClickInterceptedException, NoSuchElementException


class PublicCloudPage(BasePage):

    """All locators related to AWS Cloud"""
    aws_image = (By.XPATH, "//img[@class='w-40']")
    aws_cost = (By.XPATH, "//div[normalize-space()='Cost']")
    check_aws_cost = (By.CSS_SELECTOR, "body app-root div[class='col'] div[class='col'] div:nth-child(1) div:nth-child(1) "
                                       "div:nth-child(1) div:nth-child(1) div:nth-child(2)")
    check_all_resources = (By.XPATH, "//div[contains(@class, 'text-primary') "
                                            "and contains(@class, 'text-value') and "
                                     "contains(@class, 'pointer-link')]")
    back_button = (By.XPATH, "//button[@class='btn btn-pill btn-warning btn-sm ml-2']")
    check_aws_cost_page = (By.XPATH, "//h3[normalize-space()='service BREAKDOWN']")
    update_aws_button = (By.XPATH, "//div[@class='text-primary mb-2 text-value pointer-link']")
    sync_now_button = (By.CSS_SELECTOR, "button.action-icons.fas.fa-sync")
    schedule_history_button = (By.XPATH, "//button[@tooltip='Schedule History']")
    close_schedule_history = (By.XPATH, "//i[@class='fas fa-times']")
    change_api_key_button = (By.XPATH, "//button[@tooltip='Change API Keys']")
    azure_update_credentials = (By.XPATH, "//body//app-root//div[@class='col']//div[@class='col']"
                                          "//div[1]//div[1]//div[1]//div[2]//div[2]//button[3]")
    secret_key = (By.XPATH, "//input[@id='secret_key']")
    submit_button = (By.XPATH, "//button[normalize-space()='Submit']")
    success_message = (By.XPATH, "//div[@role='alert' and contains(@class, 'alert-success')]")
    configure_monitoring = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-chart-line font-sm ml-1']")
    access_key = (By.XPATH, "//input[@id='access_key']")
    activate_monitoring = (By.XPATH, "//button[normalize-space()='Activate Monitoring']")
    collector = (By.XPATH, "//select[@id='collectoruuid']")
    trigger_page = (By.XPATH, "//a[normalize-space()='Triggers']")
    add_trigger = (By.XPATH, "//button[@class='btn btn-pill btn-sm btn-warning font-500']")
    trigger_name = (By.XPATH, "//input[@id='name']")
    severity = (By.XPATH, "//select[@id='severity']")
    select_item = (By.XPATH, "//select[@id='item_key']")
    item_value = (By.XPATH, "//input[@id='value']")
    add_rules_button = (By.XPATH, "//button[normalize-space()='Add']")
    search_keyword = (By.XPATH, "//input[@id='prependedInput']")
    created_trigger = (By.XPATH, "//*[contains(text(),'TestTrigger')]")
    disable_icon = (By.XPATH, "//button[@class='action-icons mb-0 font-sm ml-1 fa-toggle-on fas']")
    enable_icon = (By.XPATH, "//button[@class='action-icons mb-0 font-sm ml-1 fa-toggle-off fas']")
    edit_button = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-pencil-alt font-sm ml-1']")
    delete_button = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-trash-alt font-sm ml-1']")
    confirm_delete = (By.XPATH, "//button[normalize-space()='Yes']")
    alerts_page = (By.XPATH, "//a[normalize-space()='Alerts']")
    alerts_check = (By.XPATH, "//span[@class='ml-1 font-lg']")
    create_graph_page = (By.XPATH, "//div[@class='container-fluid']//li[3]")
    support_ticket_button = (By.XPATH, "//button[@tooltip='Manage by creating support ticket']")
    enter_description = (By.XPATH, "//textarea[@id='description']")
    azure_description = (By.XPATH, "//textarea[@id='description']")
    create_ticket = (By.XPATH, "//button[normalize-space()='Create Ticket']")

    resources_link = (By.XPATH, "//span[@class='text-primary mx-2 text-value pointer-link']")
    select_location = (By.XPATH, "//button[normalize-space()='Select Location']")
    check_all = (By.XPATH, "//span[normalize-space()='US West (Oregon)']")
    card = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]/public-cloud[1]/div[1]/div[1]/"
                      "div[1]/div[1]/public-cloud-aws-summary-details[1]/div[1]/div[2]/div[2]/div[2]/table[1]"
                      "/tbody[1]/tr[1]/td[5]/div[1]")
    aws_resources_list = (By.XPATH, "//div[normalize-space()='test123']")
    check_configuration = (By.XPATH, "//h5[normalize-space()='Configuration']")
    check_account_name = (By.XPATH, "//th[normalize-space()='Account Name']")
    aws_back_button = (By.XPATH, "//button[@class='btn btn-pill btn-warning btn-sm mr-2']")

    """ Azure public Cloud Locator"""
    azure_page = (By.XPATH, "//li/a[contains(text(), 'Azure')]")
    azure_update_button = (By.CSS_SELECTOR, "div.text-primary.mb-2.text-value.pointer-link")
    client_id = (By.XPATH, "//input[@id='client_id']")
    tenant_id = (By.XPATH, "//input[@id='tenant_id']")
    client_secret = (By.XPATH, "//input[@id='client_secret']")
    back_account_list = (By.XPATH, "//a[@class='nav-link py-0']")

    """ Google Cloud Locator """
    gcp_page = (By.XPATH, "//li/a[contains(text(), 'Google Cloud')]")
    gcp_update_button = (By.CSS_SELECTOR, "body app-root div[class='col'] div[class='col'] "
                                          "div:nth-child(1) div:nth-child(1) div:nth-child(1) "
                                          "div:nth-child(1) div:nth-child(1)")
    project_id = (By.XPATH, "//input[@id='client_id']")
    service_account_info = (By.XPATH, "//textarea[@id='tenant_id']")
    add_billing_details = (By.XPATH, "//body//app-root//div[@class='col']"
                                     "//div[@class='col']//div[1]//div[1]//div[1]//div[2]//div[2]//button[4]")
    add_sustainability_details = (By.XPATH, "//body//app-root//div[@class='col']"
                                           "//div[@class='col']//div[1]//div[1]//div[1]//div[2]//div[2]//button[5]")

    """ Oracle Cloud Locator """
    oci_page = (By.XPATH, "//li[contains(@class, 'nav-item')]/a[contains(text(), 'Oracle')]")
    update_oci = (By.XPATH, "//div[@class='text-primary mb-2 text-value pointer-link']")
    oci_image = (By.XPATH, "//img[@class='w-40']")
    oci_sync_now = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-sync font-sm ml-1']")
    oci_schedule_history = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-history font-sm ml-1']")
    ticket_create_itsm = (By.XPATH, "//select[@name='create_in']")
    oci_create_ticket = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-ticket-alt font-sm ml-1']")

    def verify_aws_cloud_image(self):
        return self.find(*self.aws_image)

    def verify_aws_cloud_cost(self):
        return self.find(*self.aws_cost)

    def click_aws_cost(self):
        self.click(self.check_aws_cost)

    def click_on_resources_number(self):
        self.click(self.check_all_resources)

    def click_back_button(self):
        self.click(self.back_button)

    def verify_aws_cloud_page(self):
        return self.find(*self.check_aws_cost_page)

    def click_update_aws_button(self):
        self.click(self.update_aws_button)

    def click_sync_now_button(self):
        self.click(self.sync_now_button)

    def click_schedule_history_button(self):
        self.click(self.schedule_history_button)

    def click_close_schedule_history(self):
        self.click(self.close_schedule_history)

    def click_change_api_key(self):
        self.click(self.change_api_key_button)

    def click_secret_key(self):
        self.click(self.secret_key)

    def enter_secret_key(self, secret_key):
        self.set(self.secret_key, secret_key)

    def click_submit_button(self):
        self.click(self.submit_button)

    def verify_success_message(self):
        return self.find(*self.success_message)

    def click_configure_monitoring(self):
        self.click(self.configure_monitoring)

    def enter_access_key(self, access_key):
        self.set(self.access_key, access_key)

    def click_activate_monitoring(self):
        self.click(self.activate_monitoring)

    def click_trigger_page(self):
        self.click(self.trigger_page)

    def click_add_trigger_button(self):
        self.click(self.add_trigger)

    def enter_trigger_name(self, trigger):
        self.set(self.trigger_name, trigger)

    def click_severity(self):
        self.click(self.severity)

    def click_select_item(self):
        self.click(self.select_item)

    def enter_rules_number(self, item_value):
        self.set(self.item_value, item_value)

    def click_add_item_button(self):
        self.click(self.add_rules_button)

    def enter_search_keyword(self, search):
        self.set(self.search_keyword, search)

    def verify_searched_data(self):
        return self.find(*self.created_trigger)

    def click_update_trigger(self):
        self.click(self.edit_button)

    def click_delete_button(self):
        self.click(self.delete_button)

    def click_confirm_delete(self):
        self.click(self.confirm_delete)

    def click_alerts_page(self):
        self.click(self.alerts_page)

    def verify_alerts_page(self):
        return self.find(*self.alerts_check)

    def click_graph_page(self):
        self.click(self.create_graph_page)

    def click_support_ticket_button(self):
        self.click(self.support_ticket_button)

    def enter_ticket_description(self, description):
        self.set(self.enter_description, description)

    def click_create_ticket(self):
        self.click(self.create_ticket)

    def click_resources_link(self):
        self.click(self.resources_link)

    def verify_account_name(self):
        return self.find(*self.check_account_name)

    def select_location_list(self):
        self.click(self.select_location)

    def select_all_location(self):
        self.click(self.check_all)

    def click_card(self):
        self.click(self.card)

    def click_aws_resources_list(self):
        self.click(self.aws_resources_list)

    def verify_resources_details(self):
        return self.find(*self.check_configuration)

    def click_aws_back_button(self):
        self.click(self.aws_back_button)

    def click_azure_page(self):
        self.click(self.azure_page)

    def click_azure_update_button(self):
        self.click(self.azure_update_button)

    def enter_azure_update_credential(self, client_id, tenants_id, secret_key):
        self.set(self.client_id, client_id)
        self.set(self.tenant_id, tenants_id)
        self.set(self.client_secret, secret_key)

    def click_azure_update_credentials(self):
        self.click(self.azure_update_credentials)

    def click_back_account_list(self):
        self.click(self.back_account_list)

    def click_azure_description(self):
        self.click(self.azure_description)

    def enter_azure_description(self, azure_description):
        self.set(self.azure_description, azure_description)

    def click_gcp_page(self):
        self.click(self.gcp_page)

    def click_gcp_update_button(self):
        self.click(self.gcp_update_button)

    # def enter_gcp_configure_details(self, project_id, service_account_info):
    #     self.click(self.project_id)
    #     self.set(self.project_id, project_id)
    #     self.click(self.service_account_info)
    #     self.set(self.service_account_info, service_account_info)
    def click_on_project_id(self):
        self.click(self.project_id)

    def enter_project_id(self, project_id):
        self.set(self.project_id, project_id)

    def click_service_account_info(self):
        self.click(self.service_account_info)

    def enter_service_account_info(self, service_info):
        self.set(self.service_account_info, service_info)

    def click_add_billing_details_button(self):
        self.click(self.add_billing_details)

    def click_add_sustainability(self):
        self.click(self.add_sustainability_details)

    def click_oracle_page(self):
        self.click(self.oci_page)

    def click_oci_update(self):
        self.click(self.update_oci)

    def verify_history_by_aws_image(self):
        return self.find(*self.oci_image)

    def click_oci_sync_now(self):
        self.click(self.oci_sync_now)

    def click_oci_schedule_history(self):
        self.click(self.oci_schedule_history)

    def click_ticket_itsm_dropdown(self):
        self.click(self.ticket_create_itsm)

    def click_oci_ticket(self):
        self.click(self.oci_create_ticket)

    def select_collector(self):
        self.click(self.collector)










