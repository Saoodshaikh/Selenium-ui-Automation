import pytest
from selenium.common import StaleElementReferenceException, ElementClickInterceptedException, NoSuchElementException
from selenium.webdriver import ActionChains, Keys
from Pages.base_page import BasePage
from Pages.home_page import HomePage
from Pages.datacentre_page import DatacentrePage
from Pages.private_cloud import PrivateCloudPage
from TestData.test_data_integration import TestIntegration
from Tests.base_test import BaseTest
from TestData.test_data_datacentre import TestDataDatacentre
from TestData.test_data_private_cloud import TestPrivateCloud

from TestData.test_data_public_cloud import TestPublicCloud
import time
from selenium.webdriver.common.keys import Keys
from Pages.integration import IntegrationPage
import json
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


private_key_path = "C:\\Users\\SaudShaikh\\Downloads\\dev@unitedlayer.com_2024-05-22T08_09_40.234Z 2 (1).pem"


class TestIntegrationPage(BaseTest):

    def test_integration_page_validation(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.private_cloud_exists, 15)
        assert integration.verify_integration_page().is_displayed(), "Integration page doesn't exists"

    def test_integrate_esxi_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.integrate_button, 15)
        integration.click_integrate_button()

        integration = PrivateCloudPage(self.driver)
        try:
            integration.click_cloud_name()
        except ElementClickInterceptedException:
            integration.click_cloud_name()
        integration.enter_cloud_name(TestPrivateCloud.esxi_cloud_name)
        time.sleep(1)
        integration.click_datacentre()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(
            Keys.ENTER
        )
        action.perform()
        time.sleep(1)
        integration.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Esxi Created succesfully"

        integration.click_search_keyword()
        integration.enter_search_keyword(TestPrivateCloud.esxi_cloud_name_search)

    def test_esxi_view_details(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.wait_for_element_present(homepage.unity_view, 25)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.esxi_view_details_page, 25)
        integration.click_view_details()
        # integration.wait_for_element_clickable(integration.search_keyword, 15)
        # try:
        #     integration.click_search_keyword()
        # except ElementClickInterceptedException:
        #     integration.click_search_keyword()
        # integration.esxi_enter_keyword(TestPrivateCloud.esxi_cloud_name_search)

        assert integration.verify_esxi_cloud().is_displayed(), "ESXI Cloud doesn't exists"

    def test_integrate_vcloud_director(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_present(integration.vcloud_director_integration, 15)
        integration.click_vcloud_director_integration_button()

        integration = PrivateCloudPage(self.driver)
        integration.wait_for_element_visible(integration.cloud_name, 15)
        try:
            integration.click_cloud_name()
        except ElementClickInterceptedException:
            integration.click_cloud_name()
        integration.enter_cloud_name(TestPrivateCloud.vcloud_cloud_name)
        integration.click_datacentre()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_host_name()
        integration.enter_host_name(TestPrivateCloud.vcloud_host_name)
        integration.click_username()
        integration.enter_username(TestPrivateCloud.vcloud_username)
        integration.click_password()
        integration.enter_password(TestPrivateCloud.vcloud_password)
        integration.click_organisation_name()
        integration.enter_organisation_name(TestPrivateCloud.organisation_name)
        integration.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Vcloud Director Created succesfully"

    def test_verify_vcloud_director_view_details(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        time.sleep(2)
        integration.click_vcloud_director_view_details()

        integration.wait_for_element_visible(integration.search_keyword, 20)
        integration.click_search_keyword()
        integration.wait_for_element_clickable(integration.search_keyword, 10)
        integration.esxi_enter_keyword(TestPrivateCloud.vcloud_cloud_name_search)

        assert integration.verify_vcloud_director().is_displayed(), "Vcloud Director Cloud doesn't exists"

    def test_integrate_vmware_vcentre(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_present(integration.vmware_vcentre_integration_button, 30)
        try:
            integration.click_vmware_vcentre_integration_button()
        except NoSuchElementException:
            integration.click_vmware_vcentre_integration_button()

        integration = PrivateCloudPage(self.driver)
        integration.wait_for_element_present(integration.cloud_name, 35)
        integration.click_cloud_name()
        integration.enter_cloud_name(TestPrivateCloud.private_cloud_name_vmware)
        integration.click_discover_resources_checkbox()
        integration.click_manage_account()
        time.sleep(2)
        integration.click_datacentre()
        time.sleep(1)
        action = ActionChains(self.driver)
        for _ in range(3):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_host_name()
        integration.enter_host_name(TestPrivateCloud.private_cloud_hostname_vmware)
        integration.click_username()
        integration.enter_username(TestPrivateCloud.username_vmware)
        integration.click_password()
        integration.enter_password(TestPrivateCloud.password_vmware)
        # integration.make_scroll_down_page()
        # integration.click_resource_name()
        # integration.enter_resource_pool_name(TestPrivateCloud.resource_pool_name_vmware)
        # time.sleep(2)
        integration.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
            action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_on_next_button()
        integration.wait_for_element_present(integration.save_and_run,15)
        try:
            integration.click_save_and_run()
        except ElementClickInterceptedException:
            integration.click_save_and_run()
        integration.wait_for_element_visible(integration.success_message, 20)
        assert integration.verify_success_message().is_displayed(), "Vmware Vcentre Created succesfully"

    def test_vmware_vcentre_view_details(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        time.sleep(2)
        integration.click_vmware_view_details_button()

        integration.wait_for_element_visible(integration.search_keyword, 10)
        try:
            integration.click_search_keyword()
        except ElementClickInterceptedException:
            integration.click_search_keyword()
        integration.wait_for_element_clickable(integration.search_keyword, 10)
        integration.esxi_enter_keyword(TestPrivateCloud.private_cloud_name_vmware_search)

        integration.wait_for_element_visible(integration.cloud_controller_vmware, 10)
        assert integration.verify_vmware_vcentre_view_().is_displayed(), "Vmware  Cloud doesn't exists"

    def test_united_private_cloud_vcentre(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_present(integration.united_private_cloud_vcntre_integration, 30)
        integration.click_united_private_cloud_integration_button()
        integration = PrivateCloudPage(self.driver)
        integration.wait_for_element_clickable(integration.cloud_name, 20)
        integration.click_cloud_name()
        integration.enter_cloud_name(TestPrivateCloud.united_vmware_vcloud)
        integration.click_discover_resources_checkbox()
        integration.click_manage_account()
        time.sleep(2)
        integration.click_datacentre()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_host_name()
        integration.enter_host_name(TestPrivateCloud.private_cloud_hostname_vmware)
        integration.click_username()
        integration.enter_username(TestPrivateCloud.username_vmware)
        integration.click_password()
        integration.enter_password(TestPrivateCloud.password_vmware)
        # integration.click_resource_name()
        # integration.enter_resource_pool_name(TestPrivateCloud.resource_pool_name_vmware)
        integration.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
            action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_on_next_button()
        integration.wait_for_element_present(integration.save_and_run, 15)
        try:
            integration.click_save_and_run()
        except ElementClickInterceptedException:
            integration.click_save_and_run()
        integration.wait_for_element_visible(integration.success_message, 20)
        assert integration.verify_success_message().is_displayed(), "Vmware Vcentre Created succesfully"

    def test_united_private_cloud_view_details(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        time.sleep(3)
        integration.click_united_private_cloud_view_detail()
        integration.wait_for_element_present(integration.search_keyword, 20)
        integration.click_search_keyword()
        integration.esxi_enter_keyword(TestPrivateCloud.united_vmware_vcloud_search)

        assert integration.verify_united_private_cloud().is_displayed(), "United Private Cloud doesn't exists"

    """  Public Cloud Integration Test Cases"""

    def test_integrate_azure_account(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_present(integration.azure_account_integration_button, 30)
        integration.click_azure_account_integration_button()
        integration.click_azure_name()
        integration.enter_azure_name(TestIntegration.azure_name)
        integration.click_discover_resources_checkbox()
        integration.click_manage_account()
        integration.click_client_id()
        integration.enter_azure_client_id(TestIntegration.azure_client_id)
        integration.wait_for_element_clickable(integration.azure_secret_id,10)
        integration.click_secret_id()
        integration.enter_client_secret(TestIntegration.azure_secret_id)
        integration.click_tenant_id()
        integration.enter_tenant_id(TestIntegration.azure_tenant_id)
        # time.sleep(1)
        integration.click_subscription_id()
        integration.enter_subscription_id(TestIntegration.azure_subscription_id)
        integration.click_next_button()
        time.sleep(2)
        # integration.click_manage_checkbox()
        integration.click_next_button()
        integration.wait_for_element_clickable(integration.save_schedule_history, 15)
        integration.click_save_schedule_history()

        assert integration.verify_success_message().is_displayed(), "Couldn't integrate Azure account"

        # integration.wait_for_element_visible(integration.created_azure_cloud, 10)
        # azure = integration.verify_azure_cloud().is_displayed()
        # if azure:
        #     azure.click()
        # else:
        #     raise log.info("Couldn't found azure cloud")
        #
        # assert integration.verify_azure_resources_page().is_displayed()
        #
        # integration.click_back_button()

    def test_integrate_azure_ad_flow(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        try:
            integration.click_azure_account_integration_button()
        except NoSuchElementException:
            integration.click_azure_account_integration_button()
        integration.click_azure_name()
        integration.enter_azure_name(TestIntegration.azure_name)
        integration.click_discover_resources_checkbox()
        integration.click_manage_account()
        integration.click_azure_integration()
        integration.click_client_id()
        integration.enter_azure_client_id(TestIntegration.azure_client_id)
        integration.wait_for_element_clickable(integration.azure_secret_id, 10)
        integration.click_secret_id()
        integration.enter_client_secret(TestIntegration.azure_secret_id)
        integration.click_tenant_id()
        integration.enter_tenant_id(TestIntegration.azure_tenant_id)
        integration.click_subscription_id()
        integration.enter_subscription_id(TestIntegration.azure_subscription_id)
        integration.click_azure_attribute_mapping_resources()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_unity_one_entity()
        action = ActionChains(self.driver)
        for _ in range(5):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_azure_entity()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_add_condition()
        integration.click_unity_one_entity()
        action = ActionChains(self.driver)
        for _ in range(6):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_azure_entity()
        action = ActionChains(self.driver)
        for _ in range(3):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_add_condition()
        integration.click_unity_one_entity()
        action = ActionChains(self.driver)
        for _ in range(15):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_azure_entity()
        action = ActionChains(self.driver)
        for _ in range(6):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        integration.click_next_button()
        # integration.click_manage_checkbox()

        time.sleep(2)
        integration.click_next_button()
        integration.wait_for_element_present(integration.save_schedule_history)
        integration.click_save_schedule_history()

        assert integration.verify_success_message(), "Something went wrong"

    def test_sync_now_schedule_history_change_api_edit_delete(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        # integration.wait_for_element_visible(integration.azure_view_details, 30)
        time.sleep(3)
        integration.click_azure_view_details()
        time.sleep(2)
        try:
            integration.click_oci_sync_now()
        except NoSuchElementException:
            integration.click_oci_sync_now()
        integration.wait_for_element_visible(integration.oci_schedule_history, 10)
        integration.click_schedule_history()
        try:
            if integration.verify_sync_now_success().is_displayed():
                log.info("Sync now is showing success status")
                assert True, "Success status is verified"
                integration.click_close_schedule_history()

            elif integration.verify_sync_now_pending().is_displayed():
                log.error("Sync now is showing pending status")
                assert False, "Sync now is still showing pending status"

            elif integration.verify_sync_now_failure():
                log.error("Schedule history is showing failure status")
                assert False, "Sync now is getting failed"

            else:
                log.info("sync now status is not found")
                assert False, "Expected success status but found something else"
        except Exception as e:
            log.error(f" An error occured: {str(e)}")

        integration.click_close_schedule_history()
        # integration.click_change_api_key()
        # integration.click_cancel_change_api()
        # integration.click_change_api_key()
        # integration.click_client_id()
        # integration.enter_azure_client_id(TestIntegration.azure_client_id)
        # integration.click_tenant_id()
        # integration.enter_tenant_id(TestIntegration.azure_tenant_id)
        # integration.click_secret_id()
        # integration.enter_client_secret(TestIntegration.azure_secret_id)
        # integration.click_submit_button()
        #
        # assert integration.verify_success_message().is_displayed(), "Couldn't change the API key"

        integration.wait_for_element_visible(integration.edit_button, 15)
        integration.click_edit_button()
        integration.click_next_button()
        time.sleep(3)
        integration.click_next_button()
        integration.wait_for_element_clickable(integration.save_schedule_history, 25)
        try:
            integration.click_save_schedule_history()
        except NoSuchElementException:
            integration.click_save_schedule_history()
        integration.wait_for_element_present(integration.success_message, 20)
        assert integration.verify_success_message().is_displayed(), "Something went wrong please try again"
        integration.wait_for_element_present(integration.more_option, 20)
        integration.click_more_option()
        integration.wait_for_element_present(integration.delete_button, 25)
        integration.click_delete_button()
        integration.click_cancel_delete_button()
        integration.click_more_option()
        integration.click_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't delete , Please try again"

    def test_integrate_aws_account(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_present(integration.aws_integration_button, 30)
        integration.click_aws_integration_button()
        try:
            integration.click_aws_account_name()
        except NoSuchElementException:
            integration.click_aws_account_name()
        integration.enter_aws_name(TestIntegration.aws_name)
        integration.click_discover_resources_checkbox()
        integration.click_manage_account()
        integration.click_secret_key()
        integration.enter_secret_key(TestIntegration.aws_secret_key)
        integration.click_access_key()
        integration.enter_access_key(TestIntegration.aws_access_key)
        integration.click_next_button()
        time.sleep(3)
        # integration.click_manage_checkbox()
        integration.click_next_button()
        integration.wait_for_element_clickable(integration.save_schedule_history, 20)
        integration.click_save_schedule_history()

        assert integration.verify_success_message().is_displayed(), "Couldn't integrate AWS account"

    def test_sync_now_and_schedule_history(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        # integration.wait_for_element_present(integration.aws_view_details_button, 30)
        time.sleep(3)
        try:
            integration.click_aws_view_details_page()
        except NoSuchElementException:
            integration.click_aws_view_details_page()
        integration.wait_for_element_present(integration.aws_sync_now,15)
        integration.click_aws_sync_now()

        integration.wait_for_element_visible(integration.oci_schedule_history, 25)
        integration.click_schedule_history()
        integration.click_cancel_schedule_history()
        integration.wait_for_element_present(integration.verify_cancel_history_page, 15)
        assert integration.verify_aws_history_button().is_displayed(), "Button not working"
        # try:
        #     if integration.verify_sync_now_success().is_displayed():
        #         log.info("Sync now is showing success status")
        #         assert True, "Success status is verified"
        #
        #     elif integration.verify_sync_now_pending().is_displayed():
        #         log.error("Sync now is showing pending status")
        #         assert False, "Sync now is still showing pending status"
        #
        #     elif integration.verify_sync_now_failure():
        #         log.error("Schedule history is showing failure status")
        #         assert False, "Sync now is getting failed"
        #
        #     else:
        #         log.info("sync now status is not found")
        #         assert False, "Expected success status but found something else"
        # except Exception as e:
        #     log.error(f" An error occured: {str(e)}")

        # if integration.verify_sync_now_success().is_displayed():
        #     integration.click_close_schedule_history()
        # else:
        #     assert False, "Sync now is failed"

    def test_change_api_update_and_delete_aws(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_clickable(integration.aws_view_details_button, 20)
        integration.click_aws_view_details_page()
        integration.click_change_api_key()
        integration.click_secret_key()
        integration.enter_secret_key(TestIntegration.aws_secret_key)
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong"

        time.sleep(2)
        integration.click_edit_button()
        integration.wait_for_element_visible(integration.next_button, 10)
        try:
            integration.click_next_button()
        except ElementClickInterceptedException:
            integration.click_next_button()
        integration.wait_for_element_visible(integration.next_button, 10)
        integration.click_next_button()
        integration.click_save_schedule_history()

        assert integration.verify_success_message().is_displayed(), "Couldn't update the data"

        integration.wait_for_element_visible(integration.delete_button, 10)
        integration.click_delete_button()
        integration.click_cancel_delete_button()
        integration.click_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong"
        integration.wait_for_element_visible(integration.refresh_page, 10)
        integration.click_refresh_button()
        time.sleep(2)
        integration.click_back_button()

    """ Google Account test cases defined below """

    def test_integrate_google_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.google_cloud_integration, 10)
        integration.click_google_account_integration()
        integration.click_google_account_name()
        integration.enter_google_account_name(TestIntegration.google_cloud_name)
        integration.click_google_account_email()
        integration.enter_google_account_email(TestIntegration.google_cloud_email)
        integration.click_service_account_info()
        integration.enter_services_account_name(TestIntegration.json_data)

        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong"

        integration.select_google_cloud_region()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_show_inventory()

        # assert integration.verify_success_message().is_displayed(), "Page not found"
        assert integration.verify_vm_page().is_displayed(), "Vm's page not found"

        integration.wait_for_element_visible(integration.snap_shot_page, 10)
        integration.click_snapshot()

        assert integration.verify_snapshot_pages().is_displayed(), "Snapshot page not found"

        integration.click_container_page()

        assert integration.verify_container_page().is_displayed(), "Container page is not found"

        integration.click_gcp_back_button()

    def test_add_billing_edit_and_delete_oci_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_clickable(integration.oci_view_details_button, 10)
        integration.click_oci_view_details_button()
        integration.click_add_billing_button()
        integration.click_billing_account()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_dataset()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong"

        time.sleep(2)
        try:
            integration.click_support_ticket_button()
        except ElementClickInterceptedException:
            integration.click_support_ticket_button()
        integration.click_description()
        integration.enter_description(TestIntegration.support_ticket_description)
        time.sleep(1)
        try:
            integration.click_create_ticket()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            integration.click_create_ticket()

        assert integration.verify_success_message().is_displayed(), "Couldn't create ticket"

        time.sleep(2)
        integration.click_edit_oci_button()
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong"

        time.sleep(2)
        integration.click_delete_button()
        integration.click_cancel_delete_button()
        integration.click_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't deleted"

    def test_integrate_oracle_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)

        private_key_path = "C:\\Users\\SaudShaikh\\Downloads\\dev@unitedlayer.com_2024-05-22T08_09_40.234Z 2 (1).pem"
        integration.integrate_oci_cloud(
            account_name="OracleAccount"+formatted_date,
            user_id="ocid1.user.oc1..aaaaaaaamytkdmxkewn3fahghneeegdjy2deuvm7jcnane5wwrwnvqygpxuq",
            tenancy_id="ocid1.tenancy.oc1..aaaaaaaaysx5ddwr2sc2nh5x43trhsiowv7dtuowr2wq4qxmdk74lz7wz7aq",
            san_jose_location="San Jose",
            fingerprint="ed:0e:b6:1e:83:86:8d:d8:9b:3f:7c:e1:a7:9b:ef:ce",

        )
        time.sleep(2)
        integration.upload_private_key(private_key_path)
        # pyautogui.write(private_key_path)
        # pyautogui.press('enter')
        # log = integration.get_logger()
        # log.info(f"Uploaded Oracle Private Key from: {private_key_path}")
        integration.click_next_button()
        integration.click_manage_checkbox()
        integration.click_next_button()
        integration.click_schedule_and_manage_history()

        assert integration.verify_success_message().is_displayed(), "Couldn't create "

    def test_oci_cloud_resource(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.verify_oci_cloud_resource()
        time.sleep(2)
        integration.click_oci_sync_now()

        integration.wait_for_element_visible(integration.oci_schedule_history, 10)
        integration.click_schedule_history()
        try:
            if integration.verify_sync_now_success().is_displayed():
                log.info("Sync now is showing success status")
                assert True, "Success status is verified"
                integration.click_close_schedule_history()

            elif integration.verify_sync_now_pending().is_displayed():
                log.error("Sync now is showing pending status")
                assert False, "Sync now is still showing pending status"

            elif integration.verify_sync_now_failure():
                log.error("Schedule history is showing failure status")
                assert False, "Sync now is getting failed"

            else:
                log.info("sync now status is not found")
                assert False, "Expected success status but found something else"
        except Exception as e:
            log.error(f" An error occured: {str(e)}")

        integration.click_close_schedule_history()

        integration.click_support_ticket_button()
        integration.click_description()
        integration.enter_description(TestIntegration.support_ticket_description)
        time.sleep(1)
        integration.click_create_ticket()

        assert integration.verify_success_message().is_displayed(), "Something went wrong Please try again"

        integration.wait_for_element_visible(integration.edit_oci_cloud, 10)
        integration.click_edit_oci_button()
        integration.enter_fingerprint(TestIntegration.fingerprint)
        integration.upload_private_key(private_key_path)
        integration.click_next_button()
        integration.click_next_button()
        integration.click_save_schedule_history()

        assert integration.verify_success_message().is_displayed(), "Something went wrong"

        integration.wait_for_element_visible(integration.delete_button, 10)
        integration.click_delete_button()
        integration.click_cancel_delete_button()
        integration.click_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't delete please try again"

    def test_integrate_service_now(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.integrate_service_now_tool(
            name="TestServiceNow"+formatted_date,
            instance_url="https://dev276022.service-now.com/",
            username="admin",
            password="7bjgj8KX%/TC",
        )
        assert integration.verify_success_message().is_displayed(), "Couldn't integrate service now account"

    def test_ticket_page(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.click_service_now_view_details()
        integration.click_go_to_ticket_page()
        integration.wait_for_element_visible(integration.verify_ticket, 10)

        assert integration.verify_ticket_creation().is_displayed(), " No ticket are found , Something went wrong"

    def test_check_history_and_edit_delete(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.click_service_now_view_details()
        integration.click_history_button()
        integration.wait_for_element_visible(integration.cancel_history, 10)
        integration.click_cancel_history()
        time.sleep(2)

        integration.click_edit_button()
        integration.updated_service_now_tool(
            password="7bjgj8KX%/TC",
        )
        assert integration.verify_success_message().is_displayed(), "Something went wrong"

    def test_integrate_dynamic_crm(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.integrate_dynamic_crm(
            name="DynamicCRM"+formatted_date,
            crm_url="https://unityone.crm.dynamics.com",
            client_id="c21c8448-b8c8-447a-a1d4-b52406b2e074",
            tenant_id="4c58ac44-de56-4e32-bb40-41aa442df9d9",
            account_id="63d87c5d-689b-ee11-be37-002248264777",
            username="UOAdmin@unityonecloud.ai",
            password="aEDq:c7y"

        )
        assert integration.verify_success_message().is_displayed(), "Couldn't integrate Dynamic CRM"

    def test_search_crm_and_go_ticket_management(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.crm_view_details_button,10)
        integration.search_crm_and_check_ticket_page(
            search_keyword="DynamicCRM"
        )

    def test_update_and_delete_crm(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.crm_view_details_button, 15)
        integration.click_crm_view_details_button()
        integration.click_edit_button()
        integration.enter_crm_password(TestIntegration.crm_password)

        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Account updates successfully "

        time.sleep(2)
        integration.click_delete_button()
        integration.click_cancel_delete_button()
        integration.click_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong"

    def test_integrate_jira_account(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.jira_integrate_button, 10)
        integration.integrate_jira_account(
            jira_name="TestJira"+formatted_date,
            jira_email="dev@unitedlayer.com",
            jira_url="https://unitedlayer.atlassian.net/",
            api_token="ATATT3xFfGF0z1jIUB-rK3aEDaQZkYK0kTLs3WRedCbGHKQ2AWqIlyC1L"
                      "KTmRjoHRr3jSme3-CqNnfTNmUVOe5_acGj4_y0alS6x4wDsUzoyghfKL_dhjX5RXiB7A"
                      "XVrN9l_8e7EE_Y0GhEOFBSrb4jPDh8PqanRvAyq-tVxryvrl9YYjPa856Q=666D446B"
        )

    def test_jira_view_details_and_projects(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.jira_view_details, 20)
        integration.click_jira_view_details()
        integration.click_search_keyword()
        integration.esxi_enter_keyword(TestIntegration.jira_keyword)

        assert integration.verify_created_jira_account().is_displayed(), "Couldn't found Jira account"

        time.sleep(2)
        integration.click_edit_oci_button()
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't update the Jira Instance"

        integration.wait_for_element_visible(integration.delete_button, 15)
        integration.click_delete_button()
        integration.click_cancel_delete_button()
        integration.click_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't delete the Jira instance"





    def test_integrate_ldap(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.integrate_ldap, 15)
        integration.integrate_ldap_user(
            ldap_url="https://unity-alpha.unitedlayer.com/",
            username="sshaikh@unitedlayer.com",
            password='Saud@8286',
            domain_name="Unity"
        )

    def test_create_support_ticket_update_and_delete(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.ldap_view_detail, 10)
        integration.test_click_ldap_view_detail()
        integration.click_description()
        integration.enter_description(TestIntegration.support_ticket_description)
        time.sleep(1)
        integration.scroll_to_bottom()
        integration.click_create_ticket()
        integration.wait_for_element_visible(integration.success_message, 15)
        assert integration.verify_success_message().is_displayed(), "Couldn't create tciket"

    def test_update_and_delete_ldap(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.ldap_view_detail, 10)
        integration.click_ldap_view_details()
        integration.click_edit_ldap_user()

        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong, Please try again later"

        time.sleep(2)
        integration.click_delete_ldap_user()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't deleted"

    def test_integrate_bmc_helix(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()

        integration = IntegrationPage(self.driver)
        integration.integration_bmc_helix(
            name="TestBMC"+formatted_date,
            username="Snayak",
            password="123",
            cmdb_url="https://helixash224-demo-restapi.onbmc.com/"
        )
        integration.wait_for_element_clickable(integration.sync_existing_devices, 10)
        integration.click_sync_existing_devices()
        integration.click_unity_one_device_type_resource()
        integration.click_bmc_helix_resource_type_unity_one_bmc_helix()



    # def test_integrate_import_external_file(self):
    #     basepage = BasePage(self.driver)
    #     log = basepage.get_logger()
    #     log.info("Test execution started...")
    #
    #     homepage = HomePage(self.driver)
    #     homepage.click_unity_view()
    #     homepage.click_unity_setup()
    #     homepage.click_integration_page()
    #
    #     datacentre = DatacentrePage(self.driver)
    #     time.sleep(2)
    #     datacentre.make_scroll_down_page()
    #     integration = IntegrationPage(self.driver)
    #     integration.wait_for_element_visible(integration.integrate_upload_file, 15)
    #     integration.click_integrate_file_upload()
    #     time.sleep(1)
    #     integration.select_account_name()
    #     time.sleep(1)
    #     integration.select_account_id()
    #     integration.enter_description_import_file(TestIntegration.import_file_description)
    #     integration.click_upload_file()
    #     integration.select_upload_profile(TestIntegration.upload_file_path)
    #
    #     integration.click_submit_button()
    #
    #     assert integration.verify_success_message().is_displayed(), "Couldn't added file

    def test_integrate_ontap(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.integrate_ontap, 20)
        integration.click_integrate_ontap()
        integration.enter_ontap_name(TestIntegration.ontap_name)
        integration.enter_host_url(TestIntegration.host_url)
        integration.enter_ontap_username(TestIntegration.ontap_username)
        integration.enter_ontap_password(TestIntegration.ontap_password)
        time.sleep(1)
        integration.select_data_centre()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        integration.wait_for_element_visible(integration.collector, 15)
        integration.select_collector()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't integrate ONtap"

    def test_download_and_delete_external_file(self):
        # 3 test cases
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.upload_file_view_details, 15)
        integration.click_upload_file_view_details()
        integration.wait_for_element_visible(integration.download_file, 15)
        integration.click_download_upload_file()
        integration.wait_for_element_visible(integration.delete_file,15).click_delete_upload_file()
        integration.click_cancel_delete_button()
        integration.click_delete_upload_file()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Upload file couldn't deleted"

    def test_history_search_keyword(self):
        # 3 Test cases
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.click_bmc_helix_view_details()
        integration.wait_for_element_clickable(integration.history_button, 15)
        integration.click_bmc_history_button()
        integration.wait_for_element_present(integration.cancel_history, 15)
        # assert integration.verify_history_page().is_displayed(), "Page not found"
        try:
            integration.click_cancel_history()
        except ElementClickInterceptedException:
            integration.click_cancel_history()
        assert integration.verify_created_bmc_helix().is_displayed(), "data not found"

        integration.click_search_keyword()
        integration.esxi_enter_keyword(TestIntegration.bmc_keyword)

        assert integration.verify_created_bmc_helix().is_displayed(), "No data found "

    def test_integrate_update_and_delete_bmc(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.click_bmc_helix_view_details()
        integration.click_update_bmc_helix()
        integration.click_save_and_next_button() or integration.click_save_button()
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't updated data"

        integration.click_delete_bmc_helix()
        integration.click_cancel_delete_button()
        integration.click_delete_bmc_helix()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't delete the data"

    def test_integrate_nagios_instance(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_clickable(integration.nagios_integrate_button, 15)
        integration.click_integrate_nagios_instance()
        integration.enter_name(TestIntegration.nagios_name)
        integration.select_ingestion_type()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        integration.enter_ingestion_host_url(TestIntegration.nagios_host_url)
        integration.click_submit_button()
        assert integration.verify_success_message().is_displayed(), ("Creation of Nagios account is failed , "
                                                                     "Please check the credentials")
        integration.wait_for_element_visible(integration.delete_instance, 15)
        integration.click_nagios_delete_button()
        integration.click_cancel_button()
        integration.click_nagios_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "couldn't deleted , Something went wrong"

        integration.click_cancel_success_message()
        integration.click_cancel_success_message()
        integration.wait_for_element_clickable(integration.add_instance, 20)
        try:
            integration.add_instance_account_()
        except ElementClickInterceptedException:
            integration.add_instance_account_()
        integration.enter_name(TestIntegration.nagios_name)
        integration.select_ingestion_type()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        integration.enter_ingestion_host_url(TestIntegration.nagios_host_url)
        integration.click_submit_button()
        assert integration.verify_success_message().is_displayed(), ("Creation of Nagios account is failed , "
                                                                     "Please check the credentials")

        integration.wait_for_element_visible(integration.download_nagios_script, 15)
        integration.click_download_script()

        integration.click_copy_to_clipboard()

        assert integration.verify_success_message().is_displayed(), "Couldn't copy the script in clipboard"

    def test_enable_edit_delete_account(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.nagios_view_details, 15)
        integration.click_nagios_view_details_button()
        integration.wait_for_element_visible(integration.enable_instance, 15)
        integration.click_enable_button()

        assert integration.verify_success_message().is_displayed(), "The Switch is not working "

        integration.wait_for_element_visible(integration.disable_instance, 15)

        integration.click_disable_instance()

        assert integration.verify_success_message().is_displayed(), "Facing some issue "

        integration.wait_for_element_visible(integration.edit_nagios, 16)
        integration.click_edit_nagios_instance()
        integration.enter_ingestion_host_url(TestIntegration.nagios_new_url)
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't update the attribute"

        time.sleep(1)
        integration.click_nagios_delete_button()
        integration.click_cancel_delete_button()
        integration.click_nagios_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong "

    def test_integrate_azure_monitor(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_clickable(integration.integrate_azure_monitor, 15)
        integration.integrate_azure_monitor_event()
        integration.enter_name(TestIntegration.azure_monitor_name)
        integration.select_ingestion_type()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        integration.enter_azure_subscription_id(TestIntegration.azure_subscription_id)

        assert integration.verify_success_message().is_displayed(), ("Couldn't Integrate Azure Monitor "
                                                                     "something went wrong")

    def test_delete_zabbix_instance_first(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.view_zabbix_details, 16)
        integration.click_zabbix_view_details_button()
        try:
            instance = integration.verify_created_zabbix_instance().is_displayed()
            if instance:
                integration.click_nagios_delete_button()
                integration.click_confirm_delete_button()
                print(f"Instance with this name {instance} is deleted ")

                assert integration.verify_success_message().is_displayed(), "Something went wrong"

            else:
                pass
        except NoSuchElementException:
            print(f"An error occured while trying to delete instance")

    def test_integrate_zabbix_event(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.integrate_zabbix, 15)
        integration.click_zabbix_integration()
        integration.enter_name(TestIntegration.zabbix_name)
        integration.select_ingestion_type()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        integration.enter_zabbix_url(TestIntegration.zabbix_url)
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Invalid credentials, Please verify credentials"

        integration.wait_for_element_visible(integration.delete_instance, 15)
        integration.click_nagios_delete_button()
        integration.click_cancel_button()
        integration.click_nagios_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "couldn't deleted , Something went wrong"

        integration.click_cancel_success_message()
        integration.click_cancel_success_message()
        integration.wait_for_element_clickable(integration.add_zabbix_instance, 20)
        try:
            integration.click_add_zabbix_instance()
        except ElementClickInterceptedException:
            integration.click_add_zabbix_instance()
        integration.enter_name(TestIntegration.zabbix_name)
        integration.select_ingestion_type()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        integration.enter_ingestion_host_url(TestIntegration.zabbix_url)
        integration.click_submit_button()
        assert integration.verify_success_message().is_displayed(), ("Creation of Nagios account is failed , "
                                                                     "Please check the credentials")

        integration.wait_for_element_visible(integration.download_zabbix_script, 15)
        integration.click_download_zabbix_script()

        integration.click_zabbix_copy_to_clipboard()

        assert integration.verify_success_message().is_displayed(), "Couldn't copy the script in clipboard"

    def test_enable_disable_edit_delete_zabbix(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.view_zabbix_details, 15)
        integration.click_zabbix_view_details_button()
        integration.wait_for_element_visible(integration.enable_instance, 15)
        integration.click_enable_button()

        assert integration.verify_success_message().is_displayed(), "The Switch is not working "

        integration.wait_for_element_visible(integration.disable_instance, 15)

        integration.click_disable_instance()

        assert integration.verify_success_message().is_displayed(), "Facing some issue "

        integration.wait_for_element_visible(integration.edit_nagios, 16)
        integration.click_edit_nagios_instance()
        integration.enter_zabbix_url(TestIntegration.zabbix_new_url)
        integration.click_submit_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't update the attribute"

        time.sleep(1)
        integration.click_nagios_delete_button()
        integration.click_cancel_delete_button()
        integration.click_nagios_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "Something went wrong "

    def test_integrate_amazon_instance(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        try:
            # Directly attempt to integrate the instance
            integration.wait_for_element_visible(integration.integrate_amazon_instance, 16)
            integration.click_integrate_amazon_instance()
            integration.enter_name(TestIntegration.amazon_name)
            integration.select_ingestion_type()

            # Handle dropdown selection with ActionChains
            chain = ActionChains(self.driver)
            chain.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
            time.sleep(1)

            # Enter Zabbix URL and submit
            integration.enter_zabbix_url(TestIntegration.amazon_id)
            integration.click_submit_button()

            if integration.verify_error_messages().is_displayed():
                log.info("Instance with this id is already exists ")
                print("Instance with this id is already exists")

            else:
                assert integration.verify_success_message().is_displayed(), "Something went wrong"
                integration.wait_for_element_visible(integration.delete_instance, 15)
                integration.click_nagios_delete_button()
                integration.click_cancel_button()
                integration.click_nagios_delete_button()
                integration.click_confirm_delete_button()

                assert integration.verify_success_message().is_displayed(), "couldn't deleted , Something went wrong"

                integration.click_cancel_success_message()
                integration.click_cancel_success_message()
                integration.wait_for_element_clickable(integration.add_zabbix_instance, 20)
                try:
                    integration.click_add_zabbix_instance()
                except ElementClickInterceptedException:
                    integration.click_add_zabbix_instance()
                integration.enter_name(TestIntegration.zabbix_name)
                integration.select_ingestion_type()
                action = ActionChains(self.driver)
                action.send_keys(Keys.ARROW_DOWN)
                action.send_keys(Keys.ENTER)
                action.perform()
                time.sleep(1)

                integration.enter_ingestion_host_url(TestIntegration.zabbix_url)
                integration.click_submit_button()
                assert integration.verify_success_message().is_displayed(), ("Creation of Nagios account is failed , "
                                                                             "Please check the credentials")

                integration.wait_for_element_visible(integration.download_zabbix_script, 15)
                integration.click_download_zabbix_script()

                integration.click_zabbix_copy_to_clipboard()

                assert integration.verify_success_message().is_displayed(), "Couldn't copy the script in clipboard"
        except NoSuchElementException as e:
            log.error(f"Element not found: {str(e)}")

        except Exception as e:
            log.error(f"An unexpected error occured: {str(e)}")

    def test_enable_disable_edit_delete_amazon(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.amazon_view_details, 15)
        integration.click_amazon_view_details_button()
        time.sleep(1)
        integration.click_enable_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't disable the instance"

        integration.wait_for_element_visible(integration.disable_instance, 15)
        integration.click_disable_instance()

        assert integration.verify_success_message().is_displayed(), "couldn't disable the instance"

        integration.wait_for_element_visible(integration.edit_nagios, 10)

        integration.click_edit_nagios_instance()
        integration.enter_zabbix_url(TestIntegration.amazon_new_name)
        integration.click_submit_button()

        assert integration.verify_success_message(), "Something went wrong"

        time.sleep(2)
        integration.wait_for_element_visible(integration.delete_instance, 15)
        integration.click_nagios_delete_button()
        integration.click_cancel_delete_button()
        integration.click_nagios_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "couldn't deleted something went wrong"

    def test_integrate_oracle_instance(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        try:
            # Directly attempt to integrate the instance
            integration.wait_for_element_visible(integration.integrate_amazon_instance, 16)
            integration.click_integrate_oci_instance()
            integration.enter_name(TestIntegration.oracle_instance_name)
            integration.select_ingestion_type()

            # Handle dropdown selection with ActionChains
            chain = ActionChains(self.driver)
            chain.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
            time.sleep(1)

            # Enter Zabbix URL and submit
            integration.enter_zabbix_url(TestIntegration.oracle_id)
            integration.click_submit_button()

            if integration.verify_error_messages().is_displayed():
                log.info("Instance with this id is already exists ")
                print("Instance with this id is already exists")

            else:
                assert integration.verify_success_message().is_displayed(), "Something went wrong"
                integration.wait_for_element_visible(integration.delete_oracle, 15)
                integration.click_oracle_delete_button()
                integration.click_cancel_button()
                integration.click_oracle_delete_button()
                integration.click_confirm_delete_button()

                assert integration.verify_success_message().is_displayed(), "couldn't deleted , Something went wrong"

                integration.click_cancel_success_message()
                integration.click_cancel_success_message()
                integration.wait_for_element_clickable(integration.add_zabbix_instance, 20)
                try:
                    integration.click_add_zabbix_instance()
                except ElementClickInterceptedException:
                    integration.click_add_zabbix_instance()
                integration.enter_name(TestIntegration.oracle_instance_name)
                integration.select_ingestion_type()
                action = ActionChains(self.driver)
                action.send_keys(Keys.ARROW_DOWN)
                action.send_keys(Keys.ENTER)
                action.perform()
                time.sleep(1)

                integration.enter_ingestion_host_url(TestIntegration.oracle_id)
                integration.click_submit_button()
                assert integration.verify_success_message().is_displayed(), ("Creation of Nagios account is failed , "
                                                                             "Please check the credentials")

                # integration.wait_for_element_visible(integration.download_zabbix_script, 15)
                # integration.click_download_zabbix_script()

                integration.click_zabbix_copy_to_clipboard()

                assert integration.verify_success_message().is_displayed(), "Couldn't copy the script in clipboard"
        except NoSuchElementException as e:
            log.error(f"Element not found: {str(e)}")

        except Exception as e:
            log.error(f"An unexpected error occured: {str(e)}")

    def test_enable_disable_edit_delete_oracle(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unity_view()
        homepage.click_unity_setup()
        homepage.click_integration_page()
        time.sleep(2)
        integration = IntegrationPage(self.driver)
        integration.wait_for_element_visible(integration.oracle_view_details, 15)
        integration.click_oracle_view_details_button()
        time.sleep(1)
        integration.click_enable_button()

        assert integration.verify_success_message().is_displayed(), "Couldn't disable the instance"

        integration.wait_for_element_visible(integration.disable_instance, 15)
        integration.click_disable_instance()

        assert integration.verify_success_message().is_displayed(), "couldn't disable the instance"

        integration.wait_for_element_visible(integration.edit_nagios, 10)

        integration.click_edit_nagios_instance()
        integration.enter_zabbix_url(TestIntegration.oracle_new_id)
        integration.click_submit_button()

        assert integration.verify_success_message(), "Something went wrong"

        time.sleep(2)
        integration.wait_for_element_visible(integration.delete_instance, 15)
        integration.click_nagios_delete_button()
        integration.click_cancel_delete_button()
        integration.click_nagios_delete_button()
        integration.click_confirm_delete_button()

        assert integration.verify_success_message().is_displayed(), "couldn't deleted something went wrong"



































































