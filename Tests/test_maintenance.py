import time

import pytest
from selenium.common import ElementClickInterceptedException, NoSuchElementException, StaleElementReferenceException, \
    ElementNotInteractableException
from selenium.webdriver import ActionChains, Keys
from Tests.base_test import BaseTest
from Pages.home_page import HomePage
from Pages.base_page import BasePage
from Pages.maintenance_page import MaintenancePage
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
from TestData.test_data_maintenance import TestMaintenanceData
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")

class TestMaintenancePage(BaseTest):
    def test_add_maintenance_all_infra(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test execution started")

        home_page = HomePage(self.driver)
        home_page.click_support_module()
        home_page.click_maintenance()

        maintenance = MaintenancePage(self.driver)
        maintenance.wait_for_element_present(maintenance.maintenance, 290)
        maintenance.click_add_maintenance()
        maintenance.click_name()
        maintenance.enter_name(TestMaintenanceData.name)
        maintenance.click_description()
        maintenance.enter_description(TestMaintenanceData.description)
        maintenance.click_infrastructure()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        maintenance.click_correlate()
        maintenance.click_user_group()
        maintenance.find_pooja_email()
        maintenance.click_pooja()
        print(maintenance.s_shaikh, 'ssassaa')
        time.sleep(2)
        maintenance.click_enable_button()
        time.sleep(3)
        maintenance.click_time_zone()
        maintenance.click_start_time()
        maintenance.enter_start_date(TestMaintenanceData.start_date)
        maintenance.click_start_date()
        time.sleep(1)
        maintenance.click_hour()
        maintenance.enter_hour(TestMaintenanceData.hour)
        maintenance.click_minute()
        maintenance.enter_minute(TestMaintenanceData.minute)
        maintenance.click_end_date()
        maintenance.enter_end_date(TestMaintenanceData.end_date)
        maintenance.click_next_month()
        time.sleep(1)
        maintenance.click_end_date_calender()
        maintenance.click_end_hour()
        maintenance.enter_end_hour(TestMaintenanceData.hour)
        maintenance.click_end_minute()
        maintenance.enter_end_minute(TestMaintenanceData.minute)
        maintenance.click_submit_button()
        maintenance.wait_for_element_visible(maintenance.success_message, 15)

        assert maintenance.verify_success_message().is_displayed(), "Unable to create Schedule Maintenance"

    def test_edit_enable_disable_search_delete(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test execution started")

        home_page = HomePage(self.driver)
        home_page.click_support_module()
        home_page.click_maintenance()

        maintenance = MaintenancePage(self.driver)
        maintenance.wait_for_element_present(maintenance.search_keyword)
        maintenance.click_search_keyword()
        maintenance.enter_keyword(TestMaintenanceData.enter_keyword)
        assert maintenance.verify_maintenance_list_data().is_displayed(), "Empty list data showing"
        maintenance.click_disable_status()
        # assert maintenance.verify_status_alerts().is_displayed(), "Button not working mode"
        time.sleep(2)
        maintenance.click_enable_status()
        # assert maintenance.verify_status_alerts().is_displayed(), "Button not working"
        maintenance.wait_for_element_visible(maintenance.select_status, 15)
        maintenance.select_maintenance_status()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        maintenance.wait_for_element_present(maintenance.edit_button)
        maintenance.click_edit_button()
        time.sleep(2)
        maintenance.click_submit_button()
        assert maintenance.verify_success_message().is_displayed(), "The Edit button is not working"

        maintenance.wait_for_element_present(maintenance.delete_button)
        maintenance.click_delete_button()
        maintenance.click_confirm_delete()

        assert maintenance.verify_success_message().is_displayed(), "Couldn't able to delete data"


