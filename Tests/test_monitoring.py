from selenium.common import ElementClickInterceptedException, StaleElementReferenceException, NoSuchElementException
from selenium.webdriver import ActionChains, Keys
from Pages.base_page import BasePage
from Pages.home_page import HomePage
from Pages.monitoring_page import MonitoringPage
from TestData.test_data_monitoring import TestDataMonitoring
from Tests.base_test import BaseTest
import time


class TestMonitoring(BaseTest):
    def test_monitoring_add_group(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_edit_button()
        monitoringpage.click_add_group()
        monitoringpage.enter_group_name(TestDataMonitoring.group_name)
        monitoringpage.enter_group_description(TestDataMonitoring.group_description)
        monitoringpage.click_submit_button()

        assert monitoringpage.verify_add_device_icon().is_displayed(), f"Failed to create group"

        # actual_group_name = monitoringpage.get_created_group_name().text
        # expected_group_name = TestDataMonitoring.group_name
        # assert actual_group_name == expected_group_name, f"Expected group name '{expected_group_name}', but found '{actual_group_name}'"

    def test_monitoring_add_device(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_add_device_icon()
        monitoringpage.click_device_category_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(2)
        # basepage.wait_for_element_visible(monitoringpage.device_list_dropdown, 10)
        monitoringpage.click_device_list_dropdown()
        time.sleep(2)
        # basepage.wait_for_element_visible(monitoringpage.device_list_option, 10)
        option = monitoringpage.get_device_list_option()
        action.move_to_element(option).click().perform()
        monitoringpage.click_card_body()
        monitoringpage.click_add_device_button()

        assert monitoringpage.verify_device_status().is_displayed(), f"Failed to add device"

    def test_monitoring_NOC_view_page_validation(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        # basepage.wait_for_element_visible(homepage.unityview, 20)
        homepage.click_unityview_option()
        # basepage.wait_for_element_visible(homepage.monitoring, 20)
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)

        assert monitoringpage.verify_noc_view_page_option().is_displayed(), f"NOC view page title is not displayed"
        assert monitoringpage.verify_device_status().is_displayed(), f"Device status is not displayed"
        assert monitoringpage.verify_device_errors().is_displayed(), f"Device errors are not displayed"

        count = monitoringpage.get_error_count().text
        error_count = int(count)
        assert error_count == 0
        if error_count > 0:
            monitoringpage.click_device_errors()

        log.info("Test execution completed.")

    def test_monitoring_delete_device(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_edit_button()
        monitoringpage.click_delete_device_icon()
        monitoringpage.click_delete_no_button()

        assert monitoringpage.verify_device_status().is_displayed(), f"Device is deleted"

        monitoringpage.click_delete_device_icon()
        monitoringpage.click_delete_yes_button()

        assert monitoringpage.verify_device_status().is_displayed(), f"Failed to delete device"

    def test_monitoring_edit_delete_group(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_edit_button()
        monitoringpage.click_edit_icon()
        monitoringpage.enter_group_name(TestDataMonitoring.invalid_group_name)
        monitoringpage.click_submit_button()
        basepage.wait_for_element_visible(monitoringpage.validation_message, 10)
        assert monitoringpage.verify_validation_message().is_displayed(), f"Incorrect validation as group name is mandatory field"
        monitoringpage.enter_group_name(TestDataMonitoring.edited_group_name)
        monitoringpage.click_submit_button()

        edited_group_name = monitoringpage.get_created_group_name().text
        expected_group_name = TestDataMonitoring.edited_group_name
        assert edited_group_name == expected_group_name, f"Expected group name '{expected_group_name}', but found '{edited_group_name}'"

        try:
            monitoringpage.click_delete_icon()
        except ElementClickInterceptedException:
            monitoringpage.click_delete_icon()

        monitoringpage.click_delete_no_button()

        assert basepage.is_text_present_in_page_source(edited_group_name), f"Group is not present"

        try:
            monitoringpage.click_delete_icon()
        except ElementClickInterceptedException:
            monitoringpage.click_delete_icon()

        monitoringpage.click_delete_yes_button()

        assert basepage.is_text_present_in_page_source(edited_group_name), f"Failed to delete group"

        try:
            monitoringpage.click_refresh_button()
        except ElementClickInterceptedException:
            monitoringpage.click_refresh_button()

    def test_monitoring_system_page_validation(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_system_page_option()
        assert monitoringpage.verify_system_page_option().is_displayed(), f"System page option is not present"

    def test_monitoring_add_and_delete_widget(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_system_page_option()

        try:
            click_here_link = monitoringpage.get_click_here_link_to_add_widget()
            if click_here_link.is_displayed():
                click_here_link.click()
            else:
                monitoringpage.click_add_widget_button()
        except (NoSuchElementException, StaleElementReferenceException):
            log.warning("Click here link to add widget not found. Trying add widget button.")
            monitoringpage.click_add_widget_button()
        except Exception as e:
            log.error(f"An unexpected error occurred: {str(e)}")
            raise

        monitoringpage.click_device_type()

        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()

        time.sleep(1)
        monitoringpage.click_device_name()
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()

        monitoringpage.click_graph()
        monitoringpage.click_search_graph()
        time.sleep(1)
        monitoringpage.select_graph_option()
        monitoringpage.click_card_header()
        monitoringpage.click_submit_button()

        assert monitoringpage.verify_edit_widget_button().is_displayed(), f"Widget is not added successfully"

        # try:
        #     monitoringpage.click_filter_widget_option()
        # except NoSuchElementException:
        #     monitoringpage.click_filter_widget_option()
        #
        # action.send_keys(Keys.ARROW_DOWN)
        # action.send_keys(Keys.ENTER)
        # action.perform()
        # monitoringpage.click_update_button()

        try:
            monitoringpage.click_delete_button()



        except StaleElementReferenceException:
            monitoringpage.click_delete_button()

        monitoringpage.click_delete_yes_button()

        assert monitoringpage.verify_click_here_link().is_displayed(), f"Widget is not deleted successfully"

    def test_monitoring_configuration_page_validation(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_configuration_page_option()
        time.sleep(10)
        monitoringpage.click_all_devices()
        assert monitoringpage.verify_actions_from_menu().is_displayed(), f"Actions menu is not displayed"

    def test_monitoring_configure_single_device(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_configuration_page_option()
        time.sleep(10)
        monitoringpage.click_edit_device_configuration()
        monitoringpage.enter_SNMP_string(TestDataMonitoring.snmp_string)
        monitoringpage.click_save_button()
        monitoringpage.click_delete_no_button()
        time.sleep(2)
        # assert monitoringpage.verify_failed_configuration_msg().is_displayed(), f"Failed configuration msg is not displayed"
        assert monitoringpage.verify_not_configured_card().is_displayed(), f"Not configured card is not displayed"

    def test_monitoring_configure_multiple_devices(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_configuration_page_option()
        time.sleep(10)
        monitoringpage.click_device_checkbox_one()
        monitoringpage.click_device_checkbox_two()
        monitoringpage.click_edit_configuration_button()
        monitoringpage.click_snmp_version()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        monitoringpage.enter_SNMP_string_for_multiple_devices(TestDataMonitoring.snmp_string)
        monitoringpage.click_save_button()
        monitoringpage.click_delete_no_button()
        time.sleep(5)
        assert monitoringpage.verify_failed_configuration_msg().is_displayed(), f"Failed configuration msg is not displayed"

    def test_monitoring_filter_devices(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unityview_option()
        homepage.click_monitoring_option()

        monitoringpage = MonitoringPage(self.driver)
        monitoringpage.click_configuration_page_option()
        time.sleep(10)
        # try:
        #     monitoringpage.click_filter_device_type()
        # except NoSuchElementException:
        #     monitoringpage.click_filter_device_type()
        # action = ActionChains(self.driver)
        # action.send_keys(Keys.ARROW_DOWN)
        # action.send_keys(Keys.ENTER)
        # action.perform()
        # monitoringpage.click_filter_snmp_version()
        # action.send_keys(Keys.ARROW_DOWN)
        # action.send_keys(Keys.ARROW_DOWN)
        # action.send_keys(Keys.ENTER)
        # action.perform()
        monitoringpage.enter_device_name_or_type_in_search(TestDataMonitoring.device_type)
        monitoringpage.click_filter_button()
        assert monitoringpage.verify_device_type_from_menu().is_displayed(), f"Device type is not displayed"
