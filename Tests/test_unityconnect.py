import time

import pytest
from selenium.common import ElementClickInterceptedException, NoSuchElementException, StaleElementReferenceException, \
    ElementNotInteractableException
from selenium.webdriver import ActionChains, Keys
from Tests.base_test import BaseTest
from Pages.unityconnect_page import UnityConnectPages
from Pages.home_page import HomePage
from Pages.base_page import BasePage
from TestData.test_data_unityconnect import TestUnityConnectData
from Pages.services_page import ServicesPages
from TestData.test_data_services import TestServicesData
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


class TestUnityConnectPage(BaseTest):
    def test_add_network_connection(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.wait_for_element_clickable(home_page.unity_connect, 15)
        home_page.click_unity_connect()

        unity_connect = UnityConnectPages(self.driver)
        unity_connect.wait_for_element_visible(unity_connect.add_port)
        unity_connect.click_add_port_button()
        unity_connect.click_device_type()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
            time.sleep(1)
            action.send_keys(Keys.ENTER)
            action.perform()
        time.sleep(2)
        unity_connect.click_device_dropdown()
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
            action.send_keys(Keys.ENTER)
            action.perform()
        time.sleep(1)
        unity_connect.enter_port_number(TestUnityConnectData.port_number)
        unity_connect.click_port_dropdown()
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
            action.send_keys(Keys.ENTER)
            action.perform()
        time.sleep(1)
        unity_connect.click_submit_button()
        unity_connect.wait_for_element_present(unity_connect.success_message)

        assert unity_connect.verify_success_message().is_displayed(), "Data is not created"

    def test_statistics_action_delete(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.wait_for_element_clickable(home_page.unity_connect, 15)
        home_page.click_unity_connect()

        unity_connect = UnityConnectPages(self.driver)
        unity_connect.wait_for_element_present(unity_connect.statistics_button, 15)
        unity_connect.check_statistics()
        unity_connect.wait_for_element_visible(unity_connect.verify_ports, 15)
        assert unity_connect.verify_ports_name().is_displayed(), "ports not found"
        time.sleep(2)
        unity_connect.click_back_port_list()

        assert unity_connect.verify_connection_page().is_displayed(), "Connection page not found"
        # unity_connect.wait_for_element_present(unity_connect.delete_button)
        # unity_connect.click_delete_button()
        # unity_connect.click_cancel_delete()
        # unity_connect.click_delete_button()
        # unity_connect.click_confirm_delete()
        #
        # assert unity_connect.verify_port_deleted_message().is_displayed(), "Couldn't delete Network connection"

    def test_add_bandwidth_billing(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.wait_for_element_present(home_page.unitycloud, 15)
        home_page.click_unitycloud_option()
        home_page.wait_for_element_visible(home_page.unity_connect, 15)
        home_page.click_unity_connect()
        unity_connect = UnityConnectPages(self.driver)
        unity_connect.wait_for_element_clickable(unity_connect.bandwidth_bill_page, 25)
        try:
            unity_connect.click_bandwidth_page()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            unity_connect.click_bandwidth_page()
        time.sleep(2)
        unity_connect.click_add_bill_button()
        unity_connect.click_bill_name()
        unity_connect.enter_bill_name(TestUnityConnectData.bill_name)
        unity_connect.click_billing_ports()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        unity_connect.click_allowed_usage()
        unity_connect.enter_allowed_usage(TestUnityConnectData.bill_allowed_usage)
        unity_connect.click_cost_mb()
        unity_connect.enter_cost_mb(TestUnityConnectData.bill_cost)
        unity_connect.enter_description(TestUnityConnectData.bill_description)
        unity_connect.click_submit_button()

        assert unity_connect.verify_bill_added_successfully().is_displayed(), "Bill not added"

    def test_max_edit_delete_billing(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.wait_for_element_clickable(home_page.unity_connect, 15)
        home_page.click_unity_connect()

        unity_connect = UnityConnectPages(self.driver)
        unity_connect.wait_for_element_present(unity_connect.bandwidth_bill_page, 15)
        unity_connect.click_bandwidth_page()
        unity_connect.wait_for_element_visible(unity_connect.maximise_bill, 15)
        unity_connect.click_maximise_bill()

        assert unity_connect.verify_maximise_billing().is_displayed(), "Data not found"
        unity_connect.click_maximise_bill()
        unity_connect.click_edit_billing()
        unity_connect.click_submit_button()
        assert unity_connect.verify_success_message_msg().is_displayed(), "Couldn't update the data"

        unity_connect.wait_for_element_visible(unity_connect.delete_billing)
        unity_connect.click_delete_billing()
        unity_connect.click_confirm_delete()
        assert unity_connect.verify_success_message_msg().is_displayed(), "Couldn't able to delete billing"

    def test_add_buy_connection(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.wait_for_element_clickable(home_page.unity_connect, 15)
        home_page.click_unity_connect()

        unity_connect = UnityConnectPages(self.driver)
        unity_connect.wait_for_element_clickable(unity_connect.buy_connection_page, 15)
        unity_connect.click_buy_connection_page()
        unity_connect.wait_for_element_visible(unity_connect.add_buy_button, 15)
        try:
            unity_connect.click_buy_connection_button()
        except StaleElementReferenceException:
            unity_connect.click_buy_connection_button()
        unity_connect.click_connection_type()
        action = ActionChains(self.driver)
        for _ in range(4):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        unity_connect.click_description()
        unity_connect.enter_description(TestUnityConnectData.buy_description)
        unity_connect.click_submit_buy_button()
        assert unity_connect.verify_bill_added_successfully().is_displayed(), "buy connection is not added"
        unity_connect.wait_for_element_visible(unity_connect.filter)
        unity_connect.click_filter_data()
        unity_connect.enter_filter_data(TestUnityConnectData.filters)
        assert unity_connect.verify_private_data().is_displayed(), "Private data not found"

        unity_connect.wait_for_element_present(unity_connect.delete_button)
        unity_connect.click_delete_button()
        unity_connect.click_confirm_delete()
        assert unity_connect.verify_success_message_msg().is_displayed(), "Couldn't deleted data"










