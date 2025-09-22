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


class ServicesPages(BasePage):

    add_services = (By.XPATH, "//button[normalize-space()='Add']")
    select_services_type = (By.XPATH, "//select[@id='service_type']")
    account_name = (By.XPATH, "//input[@id='name']")
    account_email = (By.ID, 'email')
    service_account_info = (By.ID, 'service_account_info')
    submit_button = (By.XPATH, "//button[normalize-space()='Submit']")
    success_message = (By.XPATH, "//div[@role='alert' and contains(@class, 'alert-success')]")

    search_keyword = (By.XPATH, "//input[@id='prependedInput']")
    anthos_traffic_director = (By.XPATH, "//tbody/tr[1]/td[3]/button[1]")
    back_to_mesh_manager = (By.XPATH, "//a[@class='nav-link py-0 align-middle']")
    change_service_account_info = (By.XPATH, "//tbody/tr[1]/td[3]/button[3]")
    support_ticket_button = (By.XPATH, '//tbody/tr[1]/td[3]/button[5]')
    ticket_type = (By.XPATH, "//select[@id='type']")
    description = (By.XPATH, "//textarea[@id='description']")
    create_ticket_button = (By.XPATH, "//button[normalize-space()='Create Ticket']")
    cancel_button = (By.XPATH, "//button[normalize-space()='Cancel']")
    sync_button = (By.XPATH, "//button[@class='btn btn-pill btn-warning pull-right btn-sm ml-2']")
    created_in = (By.ID, "create_in")
    dynamic_crm = (By.XPATH, "//option[contains(text(), 'DynamicCRM')]")
    edit_button = (By.XPATH, "//tbody/tr[2]/td[3]/button[2]")
    delete_button = (By.XPATH, "//tbody/tr[1]/td[3]/button[4]")
    yes_delete = (By.XPATH, "//button[normalize-space()='Yes']")

    def click_add_services(self):
        self.click(self.add_services)

    def click_select_services_type(self):
        self.click(self.select_services_type)

    def enter_account_name(self, account_name):
        self.set(self.account_name, account_name)

    def enter_account_email(self, email):
        self.set(self.account_email, email)

    def click_service_account_info(self):
        self.click(self.service_account_info)

    def enter_service_account_info(self, services_account_info):
        self.set(self.service_account_info, services_account_info)

    def click_submit_button(self):
        self.click(self.submit_button)

    def verify_success_message(self):
        return self.find(*self.success_message)

    def click_search_keyword(self):
        self.click(self.search_keyword)

    def enter_search_keyword(self, keyword):
        self.set(self.search_keyword, keyword)

    def click_anthos_director(self):
        self.click(self.anthos_traffic_director)

    def click_back_to_anthos_page(self):
        self.click(self.back_to_mesh_manager)

    def click_change_account_info(self):
        self.click(self.change_service_account_info)

    def click_cancel_button(self):
        self.click(self.cancel_button)

    def click_create_ticket(self):
        self.click(self.support_ticket_button)

    def click_sync_button(self):
        self.click(self.sync_button)

    def click_created_in(self):
        self.click(self.created_in)

    def find_dynamic_crm(self):
        try:
            dynamic_crm = self.find(*self.dynamic_crm)
            dynamic_crm.click()
            return "Dynamic option selected succesfully"
        except NoSuchElementException:
            return "Dynamic option not found in dropdown"

    def enter_description(self, description):
        self.set(self.description, description)

    def click_create_ticket_button(self):
        self.click(self.create_ticket_button)

    def click_edit_button(self):
        self.click(self.edit_button)

    def click_delete_button(self):
        self.click(self.delete_button)

    def click_yes_delete_button(self):
        self.click(self.yes_delete)




