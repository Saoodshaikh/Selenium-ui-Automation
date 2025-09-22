import logging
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


class UnityConnectPages(BasePage):
    """ All the Network connection locators defined below"""
    add_port = (By.XPATH, "//button[@class='btn btn-pill btn-sm btn-warning font-500']")
    device_type = (By.ID, 'device_type')
    device = (By.ID, 'device')
    port_number = (By.ID, 'mapped_name')
    port = (By.ID, 'port')
    submit = (By.XPATH, "//button[normalize-space()='Submit']")
    success_message = (By.XPATH, "//span[normalize-space()='Port added successfully']")
    port_deleted_message = (By.XPATH, "//span[normalize-space()='Port deleted successfully']")
    bandwidth_deleted_message = (By.XPATH, "//span[normalize-space()='Bill deleted successfully']")
    statistics_button = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-chart-line font-sm ml-1']")
    select_time_dropdown = (By.XPATH, "//select[@class='form-control w-100 ng-untouched ng-pristine ng-valid']")
    update_button = (By.XPATH, "//button[@class='btn btn-warning btn-pill pull-left']")
    verify_ports = (By.XPATH, "//h4[normalize-space()='Ports']")
    back_port_list_button = (By.XPATH, "//span[normalize-space()='Ports List']")
    verify_network_connection = (By.XPATH, "//div[@class='card-header bg-transparent d-flex justify-content-between "
                                           "align-items-center py-2']")
    delete_button = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-trash-alt font-sm ml-1']")
    cancel_delete = (By.XPATH, "//button[normalize-space()='No']")
    confirm_delete = (By.XPATH, "//button[normalize-space()='Yes']")

    """ All locators related to Bandwidth page """

    bandwidth_bill_page = (By.XPATH, "//a[contains(text(),'Bandwidth Billing')]")
    add_bill_button = (By.XPATH, "//button[@class='btn btn-pill btn-sm btn-warning font-500']")
    bill_name = (By.ID, 'bill_name')
    bill_port = (By.XPATH, "//button[@class='truncate d-flex justify-content-between "
                                "align-items-center btn btn-default btn-block btn-sm']")
    allowed_usage = (By.ID, 'allowed_threshold')
    cost_mb = (By.ID, 'cost_per_mb')
    description = (By.ID, 'description')
    bandwidth_success_message = (By.XPATH, "//span[normalize-space()='Bill added successfully']")
    maximise_bill = (By.XPATH, "//button[@class='action-icons mb-0 fas font-sm ml-1 fa-caret-down']")
    billing_information = (By.XPATH, "//tbody/tr[@class='fold ng-star-inserted open']/td/div[@class='row mb-4 ng-star-inserted']/div[@class='col-12']"
                                     "/div[@class='card equalize-card']/div[@class='card-body py-2']"
                                     "/div[@class='row']/div[1]/div[1]/div[1]")
    edit_billing = (By.XPATH, "(//button[@tooltip='Edit'])")
    delete_billing = (By.XPATH, "(//button[@tooltip='Delete'])")
    success_message_msg = (By.XPATH, "//div[@role='alert' and contains(@class, 'alert-success')]")

    """ All Locator related to Buy connection"""
    buy_connection_page = (By.XPATH, "//a[contains(text(),'Buy Connection')]")
    add_buy_button = (By.XPATH, "//span[@class='font-xs-sm mx-1']")
    connection_type = (By.XPATH, "//select[@id='vxcType']")
    buy_submit_button = (By.XPATH, "//button[contains(text(),'Buy')]")
    filter = (By.XPATH, "//input[@id='prependedInput']")
    private = (By.XPATH, "//tbody/tr[1]/td[2]")

    def click_add_port_button(self):
        self.click(self.add_port)

    def click_device_type(self):
        self.click(self.device_type)

    def click_device_dropdown(self):
        self.click(self.device)

    def enter_port_number(self, port_number):
        self.set(self.port_number, port_number)

    def click_port_dropdown(self):
        self.click(self.port)

    def click_submit_button(self):
        self.click(self.submit)

    def verify_success_message(self):
        return self.find(*self.success_message)

    def check_statistics(self):
        # log = logging.getLogger(self.driver)
        # log.info('Test execution started')
        self.click(self.statistics_button)
        time.sleep(2)
        self.click(self.update_button)

    def verify_ports_name(self):
        return self.find(*self.verify_ports)

    def click_back_port_list(self):
        self.click(self.back_port_list_button)

    def verify_connection_page(self):
        return self.find(*self.verify_network_connection)

    def click_delete_button(self):
        self.click(self.delete_button)

    def click_cancel_delete(self):
        self.click(self.cancel_delete)

    def click_confirm_delete(self):
        self.click(self.confirm_delete)

    def verify_port_deleted_message(self):
        return self.find(*self.port_deleted_message)

    def click_bandwidth_page(self):
        self.click(self.bandwidth_bill_page)

    def click_add_bill_button(self):
        self.click(self.add_bill_button)

    def click_bill_name(self):
        self.click(self.bill_name)

    def enter_bill_name(self, name):
        self.set(self.bill_name, name)

    def click_billing_ports(self):
        self.click(self.bill_port)

    def click_allowed_usage(self):
        self.click(self.allowed_usage)

    def enter_allowed_usage(self, usage):
        self.set(self.allowed_usage, usage)

    def click_cost_mb(self):
        self.click(self.cost_mb)

    def enter_cost_mb(self, cost):
        self.set(self.cost_mb, cost)

    def enter_description(self, desc):
        self.set(self.description, desc)

    def verify_bill_added_successfully(self):
        return self.find(*self.bandwidth_success_message)

    def click_maximise_bill(self):
        self.click(self.maximise_bill)

    def verify_maximise_billing(self):
        return self.find(*self.billing_information)

    def click_edit_billing(self):
        self.click(self.edit_billing)

    def click_delete_billing(self):
        self.click(self.delete_billing)

    def verify_success_message_msg(self):
        return self.find(*self.success_message_msg)

    def click_buy_connection_page(self):
        self.click(self.buy_connection_page)

    def click_buy_connection_button(self):
        self.click(self.add_buy_button)

    def click_connection_type(self):
        self.click(self.connection_type)

    def click_submit_buy_button(self):
        self.click(self.buy_submit_button)

    def click_description(self):
        self.click(self.description)

    def click_filter_data(self):
        self.click(self.filter)

    def enter_filter_data(self, filters):
        self.set(self.filter, filters)

    def verify_private_data(self):
        return self.find(*self.private)







