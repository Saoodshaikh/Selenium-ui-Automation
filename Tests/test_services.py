import time

import pytest
from selenium.common import ElementClickInterceptedException, NoSuchElementException, StaleElementReferenceException, \
    ElementNotInteractableException
from selenium.webdriver import ActionChains, Keys
from Tests.base_test import BaseTest
from Pages.home_page import HomePage
from Pages.base_page import BasePage
from Pages.services_page import ServicesPages
from TestData.test_data_services import TestServicesData
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


class TestServicesPage(BaseTest):
    def test_services_page(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.wait_for_element_clickable(home_page.services, 15)
        home_page.click_services_module()

        services = ServicesPages(self.driver)
        services.wait_for_element_present(services.add_services, 10)
        services.click_add_services()
        services.click_select_services_type()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        services.enter_account_name(TestServicesData.account_name)
        services.enter_account_email(TestServicesData.account_email)
        services.enter_service_account_info(TestServicesData.json_data)
        services.click_submit_button()

        assert services.verify_success_message().is_displayed(), "Something  went wrong"

    def test_perform_action_anthos(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.wait_for_element_clickable(home_page.services, 15)
        home_page.click_services_module()

        service = ServicesPages(self.driver)
        service.wait_for_element_present(service.anthos_traffic_director, 15)
        service.click_anthos_director()
        assert service.verify_success_message().is_displayed(), "Data not fetching"

        service.wait_for_element_present(service.sync_button, 15)
        service.click_sync_button()
        service.wait_for_element_visible(service.back_to_mesh_manager)
        service.click_back_to_anthos_page()

        # Change Service Account Info
        service.wait_for_element_present(service.change_service_account_info)
        service.click_change_account_info()
        service.click_service_account_info()
        service.enter_service_account_info(TestServicesData.json_data)
        service.click_submit_button()
        assert service.verify_success_message().is_displayed(), "Account Info data is not correct, Please check"

        service.wait_for_element_present(service.create_ticket_button, 15)
        service.click_create_ticket()
        service.click_created_in()
        service.wait_for_element_present(service.dynamic_crm, 15)
        result = service.find_dynamic_crm()
        log.info(result)
        assert "successfully" in result
        service.enter_description(TestServicesData.description)
        service.click_create_ticket_button()
        assert service.verify_success_message().is_displayed(), "Ticket is not created"

        service.wait_for_element_visible(service.edit_button, 15)
        service.click_edit_button()
        service.click_submit_button()
        assert service.verify_success_message().is_displayed(), "Data couldn't be updated"

        service.wait_for_element_present(service.delete_button)
        service.click_delete_button()
        service.click_yes_delete_button()
        assert service.verify_success_message().is_displayed(), "Something went wrong"
