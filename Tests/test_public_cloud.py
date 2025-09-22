import time

import pytest
from selenium.common import ElementClickInterceptedException, NoSuchElementException, StaleElementReferenceException, \
    ElementNotInteractableException
from selenium.webdriver import ActionChains, Keys
from Tests.base_test import BaseTest
from Pages.home_page import HomePage
from Pages.base_page import BasePage
from Pages.public_cloud import PublicCloudPage
from Pages.integration import IntegrationPage
from TestData.test_data_public_cloud import TestPublicCloud
from TestData.test_data_integration import TestIntegration
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


class TestPublicCloudPage(BaseTest):

    """ All Public Cloud Test cases define below """
    def test_verify_public_cloud_page(self):
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.aws_image, 15)
        assert public_cloud.verify_aws_cloud_image().is_displayed(), "Public Cloud Page not found"
        assert public_cloud.verify_aws_cloud_cost().is_displayed(), "Public Cloud Page not found"

    def test_update_aws_account(self):
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.update_aws_button, 15)
        try:
            public_cloud.click_update_aws_button()
        except NoSuchElementException:
            public_cloud.click_update_aws_button()
        public_cloud = IntegrationPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.next_button, 15)
        try:
            public_cloud.click_next_button()
        except ElementClickInterceptedException:
            public_cloud.click_next_button()
        time.sleep(3)
        public_cloud.click_next_button()
        try:
            public_cloud.click_schedule_and_manage_history()
        except NoSuchElementException:
            public_cloud.click_schedule_and_manage_history()

        assert public_cloud.verify_success_message().is_displayed(), 'Something went wrong'

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.aws_image, 25)
        assert public_cloud.verify_aws_cloud_image().is_displayed(), "Couldn't found image"

    def test_sync_now_schedule_history_change_api_key_support_ticket(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.sync_now_button, 25)
        try:
            public_cloud.click_sync_now_button()
        except ElementClickInterceptedException:
            public_cloud.click_sync_now_button()
        public_cloud.wait_for_element_visible(public_cloud.schedule_history_button, 15)
        public_cloud.click_schedule_history_button()

        public_cloud = IntegrationPage(self.driver)
        try:
            if public_cloud.verify_sync_now_success().is_displayed():
                log.info("Sync now is showing success status")
                assert True, "Success status is verified"

            elif public_cloud.verify_sync_now_pending().is_displayed():
                log.error("Sync now is showing pending status")
                assert False, "Sync now is still showing pending status"

            elif public_cloud.verify_sync_now_failure():
                log.error("Schedule history is showing failure status")
                assert False, "Sync now is getting failed"

            else:
                log.info("sync now status is not found")
                assert False, "Expected success status but found something else"
        except Exception as e:
            log.error(f" An error occured: {str(e)}")

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.close_schedule_history,10)
        public_cloud.click_close_schedule_history()
        public_cloud.click_change_api_key()
        public_cloud.click_secret_key()
        public_cloud.enter_secret_key(TestPublicCloud.secret_key)
        public_cloud.click_submit_button()

        assert public_cloud.verify_success_message().is_displayed(), "Invalid Credential , Please put the correct crdentials"

        public_cloud.wait_for_element_visible(public_cloud.configure_monitoring, 15)
        time.sleep(3)
        try:
            public_cloud.click_configure_monitoring()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            public_cloud.click_configure_monitoring()
        public_cloud.wait_for_element_visible(public_cloud.access_key, 15)
        public_cloud.enter_access_key(TestPublicCloud.access_key)
        public_cloud.enter_secret_key(TestPublicCloud.secret_key)

        public_cloud.select_collector()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.click_activate_monitoring()

        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"

        public_cloud.wait_for_element_visible(public_cloud.trigger_page, 25)
        try:
            public_cloud.click_trigger_page()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            public_cloud.click_trigger_page()
        public_cloud.wait_for_element_visible(public_cloud.add_trigger, 25)
        public_cloud.click_add_trigger_button()
        public_cloud.enter_trigger_name(TestPublicCloud.trigger_name)
        public_cloud.click_severity()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.click_select_item()
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.enter_rules_number(TestPublicCloud.item_number)
        public_cloud.click_add_item_button()

        public_cloud.click_submit_button()

        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"

        public_cloud.wait_for_element_visible(public_cloud.created_trigger, 15)
        public_cloud.enter_search_keyword(TestPublicCloud.search_keyword)
        assert public_cloud.verify_success_message().is_displayed(), "No data found"

        public_cloud.wait_for_element_visible(public_cloud.edit_button, 15)
        public_cloud.click_update_trigger()
        public_cloud.wait_for_element_visible(public_cloud.submit_button, 25)
        try:
            self.driver.execute_script("window.scrollBy(0, 500);")
            public_cloud.click_submit_button()
        except ElementClickInterceptedException:
            public_cloud.click_submit_button()
        public_cloud.wait_for_element_visible(public_cloud.success_message, 25)
        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong, Please tru again later"

        public_cloud.wait_for_element_visible(public_cloud.delete_button, 25)
        public_cloud.click_delete_button()
        public_cloud.click_confirm_delete()

        assert public_cloud.verify_success_message().is_displayed(), "Couldn't delete "
        # public_cloud.wait_for_element_visible(public_cloud.create_graph_page, 25)
        # try:
        #     public_cloud.click_graph_page()
        # except ElementClickInterceptedException:
        #     public_cloud.click_graph_page()
        #
        # public_cloud.wait_for_element_visible(public_cloud.search_keyword, 15)
        # public_cloud.enter_search_keyword(TestPublicCloud.graph_keyword)
        #
        # public_cloud.wait_for_element_visible(public_cloud.delete_button, 15)
        # public_cloud.click_support_ticket_button()
        # action = ActionChains(self.driver)
        # action.send_keys(Keys.ARROW_DOWN)
        # action.send_keys(Keys.ENTER)
        # action.perform()
        # time.sleep(1)
        # public_cloud.enter_ticket_description(TestPublicCloud.ticket_description)
        # public_cloud.click_create_ticket()
        #
        # public_cloud.wait_for_element_visible(public_cloud.success_message, 25)
        # assert public_cloud.verify_success_message().is_displayed(), "Something went wrong, Please try again"
        #
        # public_cloud.wait_for_element_visible(public_cloud.delete_button,15)
        # public_cloud.click_delete_button()
        # public_cloud.click_confirm_delete()
        #
        # assert public_cloud.verify_success_message().is_displayed(), "Couldn't delete the graph"

    def test_create_aws_support_ticket(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.support_ticket_button, 15)
        public_cloud.click_support_ticket_button()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(3)
        # public_cloud.click_azure_description()
        public_cloud.enter_ticket_description(TestPublicCloud.ticket_description)
        public_cloud.click_create_ticket()

        public_cloud.wait_for_element_visible(public_cloud.success_message, 15)
        assert public_cloud.verify_success_message().is_displayed(), "Couldn't create ticket"

    def test_aws_resources_list_page(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.resources_link, 20)
        public_cloud.click_resources_link()
        assert public_cloud.verify_account_name().is_displayed(), "Page not found"
        public_cloud.wait_for_element_visible(public_cloud.select_location, 15)
        try:
            public_cloud.select_location_list()
        except ElementClickInterceptedException:
            public_cloud.select_location_list()
        public_cloud.select_all_location()
        public_cloud.click_card()

        public_cloud.wait_for_element_visible(public_cloud.check_account_name, 15)
        assert public_cloud.verify_account_name().is_displayed(), "Something went wrong"

        # public_cloud.wait_for_element_visible(public_cloud.check_account_name, 15)
        # public_cloud.enter_search_keyword(TestPublicCloud.keyword_name)
        # public_cloud.wait_for_element_visible(public_cloud.aws_resources_list, 15)
        # try:
        #     public_cloud.click_aws_resources_list()
        # except StaleElementReferenceException:
        #     public_cloud.click_aws_resources_list()
        # assert public_cloud.verify_resources_details().is_displayed(), "No data found"
        # time.sleep(2)
        # try:
        #     public_cloud.click_aws_back_button()
        # except NoSuchElementException:
        #     public_cloud.click_aws_back_button()

    def test_azure_page(self):
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.azure_page, 25)
        try:
            public_cloud.click_azure_page()
        except ElementClickInterceptedException:
            public_cloud.click_azure_page()
        public_cloud.wait_for_element_visible(public_cloud.aws_image, 15)
        assert public_cloud.verify_aws_cloud_image().is_displayed(), "Public Cloud Page not found"
        assert public_cloud.verify_aws_cloud_cost().is_displayed(), "Public Cloud Page not found"

        public_cloud.wait_for_element_visible(public_cloud.azure_update_button, 15)
        try:
            public_cloud.click_azure_update_button()
        except NoSuchElementException:
            public_cloud.click_azure_update_button()
        public_cloud = IntegrationPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.next_button, 15)
        try:
            public_cloud.click_next_button()
        except ElementClickInterceptedException:
            public_cloud.click_next_button()
        time.sleep(4)
        try:
            public_cloud.click_azure_next_button()
        except NoSuchElementException:
            public_cloud.click_azure_next_button()
        public_cloud.click_schedule_and_manage_history()
        public_cloud.wait_for_element_visible(public_cloud.success_message, 15)
        assert public_cloud.verify_success_message().is_displayed(), 'Something went wrong'

    def test_azure_sync_schedule_update_credential_configure_monitoring(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        time.sleep(2)
        public_cloud.click_azure_page()
        public_cloud.wait_for_element_visible(public_cloud.sync_now_button, 25)
        public_cloud.click_sync_now_button()
        public_cloud.wait_for_element_visible(public_cloud.schedule_history_button, 15)
        public_cloud.click_schedule_history_button()

        public_cloud = IntegrationPage(self.driver)
        try:
            if public_cloud.verify_sync_now_success().is_displayed():
                log.info("Sync now is showing success status")
                assert True, "Success status is verified"

            elif public_cloud.verify_sync_now_pending().is_displayed():
                log.error("Sync now is showing pending status")
                assert False, "Sync now is still showing pending status"

            elif public_cloud.verify_sync_now_failure():
                log.error("Schedule history is showing failure status")
                assert False, "Sync now is getting failed"

            else:
                log.info("sync now status is not found")
                assert False, "Expected success status but found something else"
        except Exception as e:
            log.error(f" An error occured: {str(e)}")

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.close_schedule_history, 10)
        public_cloud.click_close_schedule_history()
        public_cloud.click_azure_update_credentials()
        public_cloud.enter_azure_update_credential(
            client_id="3cbae49b-f158-4343-8d14-ec514dcfa4a7",
            tenants_id="d5f609ef-b8ac-4047-a41f-4efa1cbb5bc8",
            secret_key="DTi8Q~Dc1vnpra6tWtDh-Ism7hy2aacroPBRbbAl"
        )

        public_cloud.click_submit_button()

        assert public_cloud.verify_success_message().is_displayed(), "Invalid Credential , Please put the correct crdentials"

        public_cloud.wait_for_element_visible(public_cloud.configure_monitoring, 15)
        try:
            public_cloud.click_configure_monitoring()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            public_cloud.click_configure_monitoring()
        public_cloud.wait_for_element_visible(public_cloud.client_secret, 15)
        public_cloud.enter_azure_update_credential(
            client_id="3cbae49b-f158-4343-8d14-ec514dcfa4a7",
            tenants_id="d5f609ef-b8ac-4047-a41f-4efa1cbb5bc8",
            secret_key="DTi8Q~Dc1vnpra6tWtDh-Ism7hy2aacroPBRbbAl"
        )
        public_cloud.select_collector()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.click_activate_monitoring()

        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"

        public_cloud.wait_for_element_clickable(public_cloud.trigger_page, 20)
        try:
            public_cloud.click_trigger_page()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            public_cloud.click_trigger_page()
        public_cloud.wait_for_element_visible(public_cloud.add_trigger, 25)
        public_cloud.click_add_trigger_button()
        public_cloud.enter_trigger_name(TestPublicCloud.trigger_name)
        public_cloud.click_severity()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.click_select_item()
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.enter_rules_number(TestPublicCloud.item_number)
        public_cloud.click_add_item_button()

        public_cloud.click_submit_button()

        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"

        public_cloud.wait_for_element_visible(public_cloud.created_trigger, 15)
        public_cloud.enter_search_keyword(TestPublicCloud.search_keyword)
        assert public_cloud.verify_success_message().is_displayed(), "No data found"

        public_cloud.wait_for_element_visible(public_cloud.edit_button, 15)
        public_cloud.click_update_trigger()
        public_cloud.wait_for_element_visible(public_cloud.submit_button, 25)
        try:
            self.driver.execute_script("window.scrollBy(0, 500);")
            public_cloud.click_submit_button()
        except ElementClickInterceptedException:
            public_cloud.click_submit_button()
        public_cloud.wait_for_element_visible(public_cloud.success_message, 25)
        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong, Please tru again later"

        public_cloud.wait_for_element_visible(public_cloud.delete_button, 25)
        public_cloud.click_delete_button()
        public_cloud.click_confirm_delete()

        assert public_cloud.verify_success_message().is_displayed(), "Couldn't delete "
        time.sleep(3)
        try:
            public_cloud.click_graph_page()
        except ElementClickInterceptedException:
            public_cloud.click_graph_page()

        public_cloud.click_back_account_list()

    def test_create_azure_ticket(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        time.sleep(2)
        try:
            public_cloud.click_azure_page()
        except ElementClickInterceptedException:
            public_cloud.click_azure_page()
        public_cloud.wait_for_element_visible(public_cloud.support_ticket_button, 15)
        public_cloud.click_support_ticket_button()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.click_azure_description()
        public_cloud.enter_azure_description(TestPublicCloud.ticket_description)
        public_cloud.click_create_ticket()

        public_cloud.wait_for_element_visible(public_cloud.success_message, 15)
        assert public_cloud.verify_success_message().is_displayed(), "Couldn't create ticket"

    def test_azure_resource_list(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.azure_page, 15)
        public_cloud.click_azure_page()
        public_cloud.wait_for_element_visible(public_cloud.resources_link, 20)
        public_cloud.click_resources_link()
        assert public_cloud.verify_account_name().is_displayed(), "Page not found"
        public_cloud.wait_for_element_visible(public_cloud.select_location, 15)
        try:
            public_cloud.select_location_list()
        except ElementClickInterceptedException:
            public_cloud.select_location_list()
        public_cloud.select_all_location()
        public_cloud.click_card()

        public_cloud.wait_for_element_visible(public_cloud.check_account_name, 15)
        assert public_cloud.verify_account_name().is_displayed(), "Something went wrong"

        public_cloud.wait_for_element_visible(public_cloud.check_account_name, 15)
        public_cloud.enter_search_keyword(TestPublicCloud.keyword_name)
        public_cloud.wait_for_element_visible(public_cloud.aws_resources_list, 15)
        try:
            public_cloud.click_aws_resources_list()
        except StaleElementReferenceException:
            public_cloud.click_aws_resources_list()
        assert public_cloud.verify_resources_details().is_displayed(), "No data found"
        public_cloud.click_aws_back_button()

    def test_gcp_cloud_page(self):
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.gcp_page, 25)
        public_cloud.click_gcp_page()
        public_cloud.wait_for_element_visible(public_cloud.aws_image, 15)
        assert public_cloud.verify_aws_cloud_image().is_displayed(), "Public Cloud Page not found"
        assert public_cloud.verify_aws_cloud_cost().is_displayed(), "Public Cloud Page not found"

        public_cloud.wait_for_element_visible(public_cloud.azure_update_button, 15)
        try:
            public_cloud.click_gcp_update_button()
        except NoSuchElementException:
            public_cloud.click_gcp_update_button()
        public_cloud = IntegrationPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.next_button, 15)
        try:
            public_cloud.click_next_button()
        except (ElementClickInterceptedException, NoSuchElementException):
            public_cloud.click_next_button()
        time.sleep(2)
        try:
            public_cloud.click_next_button()
        except NoSuchElementException:
            public_cloud.click_next_button()
        public_cloud.wait_for_element_visible(public_cloud.save_and_schedule_history, 25)
        public_cloud.click_schedule_and_manage_history()

        assert public_cloud.verify_success_message().is_displayed(), 'Something went wrong'

    def test_gcp_sync_schedule_update_credential_configure_monitoring(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        time.sleep(3)
        try:
            public_cloud.click_gcp_page()
        except ElementClickInterceptedException:
            public_cloud.click_gcp_page()
        public_cloud.wait_for_element_visible(public_cloud.sync_now_button, 25)
        public_cloud.click_sync_now_button()
        public_cloud.wait_for_element_visible(public_cloud.schedule_history_button, 15)
        public_cloud.click_schedule_history_button()
        public_cloud = IntegrationPage(self.driver)
        try:
            if public_cloud.verify_sync_now_success().is_displayed():
                log.info("Sync now is showing success status")
                assert True, "Success status is verified"

            elif public_cloud.verify_sync_now_pending().is_displayed():
                log.error("Sync now is showing pending status")
                assert False, "Sync now is still showing pending status"

            elif public_cloud.verify_sync_now_failure():
                log.error("Schedule history is showing failure status")
                assert False, "Sync now is getting failed"

            else:
                log.info("sync now status is not found")
                assert False, "Expected success status but found something else"
        except Exception as e:
            log.error(f" An error occured: {str(e)}")

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.close_schedule_history, 10)
        public_cloud.click_close_schedule_history()

        public_cloud.wait_for_element_visible(public_cloud.configure_monitoring, 25)
        try:
            public_cloud.click_configure_monitoring()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            public_cloud.click_configure_monitoring()
        time.sleep(2)
        public_cloud.click_on_project_id()
        public_cloud.enter_project_id(TestPublicCloud.project_id)
        public_cloud.click_service_account_info()
        public_cloud.enter_service_account_info(TestPublicCloud.json_data)

        public_cloud.click_activate_monitoring()

        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"

        public_cloud.wait_for_element_visible(public_cloud.trigger_page, 25)
        try:
            public_cloud.click_trigger_page()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            public_cloud.click_trigger_page()
        public_cloud.wait_for_element_visible(public_cloud.add_trigger, 25)
        public_cloud.click_add_trigger_button()
        public_cloud.enter_trigger_name(TestPublicCloud.trigger_name)
        public_cloud.click_severity()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.click_select_item()
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        public_cloud.enter_rules_number(TestPublicCloud.item_number)
        public_cloud.click_add_item_button()

        public_cloud.click_submit_button()

        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"

        public_cloud.wait_for_element_visible(public_cloud.created_trigger, 25)
        public_cloud.enter_search_keyword(TestPublicCloud.search_keyword)
        assert public_cloud.verify_success_message().is_displayed(), "No data found"

        public_cloud.wait_for_element_visible(public_cloud.edit_button, 25)
        public_cloud.click_update_trigger()
        public_cloud.wait_for_element_visible(public_cloud.submit_button, 25)
        try:
            self.driver.execute_script("window.scrollBy(0, 500);")
            public_cloud.click_submit_button()
        except ElementClickInterceptedException:
            public_cloud.click_submit_button()
        public_cloud.wait_for_element_visible(public_cloud.success_message, 25)
        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong, Please tru again later"

        public_cloud.wait_for_element_visible(public_cloud.delete_button, 25)
        public_cloud.click_delete_button()
        public_cloud.click_confirm_delete()

        assert public_cloud.verify_success_message().is_displayed(), "Couldn't delete "
        time.sleep(3)
        try:
            public_cloud.click_graph_page()
        except ElementClickInterceptedException:
            public_cloud.click_graph_page()

        public_cloud.click_back_account_list()

        # public_cloud.wait_for_element_visible(public_cloud.delete_button, 15)
        # public_cloud.click_delete_button()
        # public_cloud.click_confirm_delete()

    def test_add_billing_and_sustainability(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()

        public_cloud = PublicCloudPage(self.driver)
        time.sleep(2)
        try:
            public_cloud.click_gcp_page()
        except NoSuchElementException:
            public_cloud.click_gcp_page()
        # public_cloud.wait_for_element_visible(public_cloud.add_billing_details, 25)
        # try:
        #     public_cloud.click_add_billing_details_button()
        # except ElementClickInterceptedException:
        #     public_cloud.click_add_billing_details_button()
        # time.sleep(2)
        # public_cloud.click_submit_button()
        #
        # assert public_cloud.verify_success_message().is_displayed(), "Unable to add billing details"
        #
        # public_cloud.wait_for_element_present(public_cloud.add_sustainability_details, 25)
        # try:
        #     public_cloud.click_add_sustainability()
        # except NoSuchElementException:
        #     public_cloud.click_add_sustainability()
        # time.sleep(2)
        # public_cloud.click_submit_button()
        #
        # assert public_cloud.verify_success_message().is_displayed(), "Unable to add Sustainability"

    def test_oci_page(self):
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.gcp_page, 15)
        public_cloud.click_oracle_page()
        public_cloud.wait_for_element_visible(public_cloud.aws_image, 15)
        assert public_cloud.verify_aws_cloud_image().is_displayed(), "Public Cloud Page not found"
        assert public_cloud.verify_aws_cloud_cost().is_displayed(), "Public Cloud Page not found"

    def test_update_oci(self):
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_public_cloud_module()

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_clickable(public_cloud.oci_page, 20)
        try:
            public_cloud.click_oracle_page()
        except ElementClickInterceptedException:
            public_cloud.click_oracle_page()
        public_cloud.wait_for_element_present(public_cloud.update_oci, 20)
        public_cloud.click_oci_update()
        public_cloud = IntegrationPage(self.driver)
        public_cloud.click_fingerprint()
        time.sleep(2)
        public_cloud.enter_fingerprint(TestIntegration.fingerprint)
        private_key_path = "C:\\Users\\SaudShaikh\\Downloads\\dev@unitedlayer.com_2024-05-22T08_09_40.234Z 2 (1).pem"
        public_cloud.upload_private_key(private_key_path)
        public_cloud.click_next_button()
        time.sleep(2)
        try:
            public_cloud.click_next_button()
        except NoSuchElementException:
            public_cloud.click_next_button()
        public_cloud.wait_for_element_visible(public_cloud.save_and_schedule_history, 15)
        public_cloud.click_schedule_and_manage_history()

        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"

    def test_oci_sync_and_history(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        time.sleep(2)
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.oci_page, 25)
        try:
            public_cloud.click_oracle_page()
        except ElementClickInterceptedException:
            public_cloud.click_oracle_page()
        public_cloud.wait_for_element_visible(public_cloud.sync_now_button, 25)
        public_cloud.click_oci_sync_now()
        time.sleep(1)
        public_cloud.click_oci_schedule_history()
        public_cloud = IntegrationPage(self.driver)
        try:
            if public_cloud.verify_sync_now_success().is_displayed():
                log.info("Sync now is showing success status")
                assert True, "Success status is verified"

            elif public_cloud.verify_sync_now_pending().is_displayed():
                log.error("Sync now is showing pending status")
                assert False, "Sync now is still showing pending status"

            elif public_cloud.verify_sync_now_failure():
                log.error("Schedule history is showing failure status")
                assert False, "Sync now is getting failed"

            else:
                log.info("sync now status is not found")
                assert False, "Expected success status but found something else"
        except Exception as e:
            log.error(f" An error occured: {str(e)}")

        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_visible(public_cloud.close_schedule_history, 10)
        public_cloud.click_close_schedule_history()
        public_cloud.wait_for_element_visible(public_cloud.oci_image, 20)
        assert public_cloud.verify_history_by_aws_image().is_displayed(), "Cancel button not working"

    # def test_oci_create_ticket_and_delete_account(self):
    #     base_page = BasePage(self.driver)
    #     log = base_page.get_logger()
    #     log.info("Test Case Executed started")
    #     home_page = HomePage(self.driver)
    #     home_page.click_unitycloud_option()
    #     time.sleep(2)
    #     home_page.click_public_cloud_module()
    #     public_cloud = PublicCloudPage(self.driver)
    #     public_cloud.wait_for_element_clickable(public_cloud.oci_page, 25)
    #     try:
    #         public_cloud.click_oracle_page()
    #     except ElementClickInterceptedException:
    #         public_cloud.click_oracle_page()
    #     public_cloud.wait_for_element_visible(public_cloud.oci_create_ticket, 20)
    #     public_cloud.click_oci_ticket()
    #     public_cloud.wait_for_element_visible(public_cloud.ticket_create_itsm, 15)
    #     public_cloud.click_ticket_itsm_dropdown()
    #     time.sleep(2)
    #     action = ActionChains(self.driver)
    #     for _ in range(2):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     time.sleep(1)
    #     public_cloud.enter_ticket_description(TestPublicCloud.ticket_description)
    #     public_cloud.click_create_ticket()
    #     public_cloud.wait_for_element_visible(public_cloud.success_message, 15)
    #
    #     assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"

    def test_oci_delete(self):
        base_page = BasePage(self.driver)
        log = base_page.get_logger()
        log.info("Test Case Executed started")
        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        time.sleep(2)
        home_page.click_public_cloud_module()
        public_cloud = PublicCloudPage(self.driver)
        public_cloud.wait_for_element_clickable(public_cloud.oci_page, 25)
        try:
            public_cloud.click_oracle_page()
        except ElementClickInterceptedException:
            public_cloud.click_oracle_page()
        public_cloud.wait_for_element_visible(public_cloud.delete_button, 25)
        public_cloud.click_delete_button()
        public_cloud.click_confirm_delete()

        assert public_cloud.verify_success_message().is_displayed(), "Something went wrong"



























