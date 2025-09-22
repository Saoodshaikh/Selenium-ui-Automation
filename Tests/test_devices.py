import time
from selenium.webdriver import ActionChains, Keys
from Pages.base_page import BasePage
from Pages.devices_page import DevicesPage
from Pages.home_page import HomePage
from TestData.test_data_devices import TestDataDevices
from Tests.base_test import BaseTest
from selenium.common import ElementClickInterceptedException, NoSuchElementException, StaleElementReferenceException


class TestDevices(BaseTest):

    def test_devices_switches(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_devices_option()

        devicespage = DevicesPage(self.driver)
        try:
            devicespage.click_switches_page_option()
        except ElementClickInterceptedException:
            devicespage.click_switches_page_option()

        devicespage.click_add_switch_button()
        devicespage.enter_name(TestDataDevices.name)
        devicespage.enter_management_ip(TestDataDevices.management_ip)
        devicespage.click_manufacturer()
        action = ActionChains(self.driver)
        action.send_keys("d").send_keys(Keys.ENTER).perform()
        time.sleep(2)
        try:
            devicespage.click_model()
        except NoSuchElementException:
            devicespage.click_model()
        try:
            action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
        except NoSuchElementException:
            action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
        devicespage.click_datacenter()
        action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
        devicespage.enter_size(TestDataDevices.size)
        devicespage.click_collector()
        action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
        devicespage.click_submit_button()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to add switch"
        time.sleep(2)
        devicespage.enter_search_devices(TestDataDevices.name)
        time.sleep(1)
        try:
            devicespage.click_horizontal_dots_menu()
        except (NoSuchElementException, StaleElementReferenceException, ElementClickInterceptedException):
            devicespage.click_horizontal_dots_menu()

        try:
            devicespage.click_edit_button()
        except NoSuchElementException:
            devicespage.click_edit_button()
        time.sleep(1)

        try:
            devicespage.enter_asset_tag(TestDataDevices.asset_tag)
        except NoSuchElementException:
            devicespage.enter_asset_tag(TestDataDevices.asset_tag)
        devicespage.click_submit_button()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to update switch"
        time.sleep(2)
        try:
            devicespage.click_support_ticket_icon()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            devicespage.click_support_ticket_icon()
        devicespage.enter_description(TestDataDevices.description)
        basepage.scroll_to_bottom()
        time.sleep(1)
        create_button = devicespage.get_create_ticket_button()
        action.move_to_element(create_button).click().perform()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to create ticket"
        time.sleep(2)
        try:
            devicespage.click_horizontal_dots_menu()
        except (NoSuchElementException, StaleElementReferenceException, ElementClickInterceptedException):
            devicespage.click_horizontal_dots_menu()
        devicespage.click_alert_notification_icon()
        devicespage.enter_username_email(TestDataDevices.username_email)
        action.send_keys(Keys.ENTER).perform()
        devicespage.click_submit_button()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to set alert notification"
        time.sleep(1)
        devicespage.click_on_created_device()
        devicespage.click_edit_icon()
        devicespage.enter_serial_number(TestDataDevices.serial_number)
        devicespage.click_update_button()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to update switch from details page"
        time.sleep(2)
        switch_list = devicespage.get_switch_list()
        action.move_to_element(switch_list).click().perform()
        try:
            devicespage.click_horizontal_dots_menu()
        except (NoSuchElementException, StaleElementReferenceException, ElementClickInterceptedException):
            devicespage.click_horizontal_dots_menu()
        devicespage.click_delete_icon()
        devicespage.click_yes_option()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to delete switch"

    def test_devices_firewalls(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_devices_option()

        devicespage = DevicesPage(self.driver)
        try:
            devicespage.click_firewalls_page_option()
        except ElementClickInterceptedException:
            devicespage.click_firewalls_page_option()

        assert devicespage.verify_add_firewall_button().is_displayed(), f"Failed to load firewall page"

        try:
            devicespage.click_add_firewall_button()
        except ElementClickInterceptedException:
            devicespage.click_add_firewall_button()

        devicespage.enter_name(TestDataDevices.name)
        devicespage.enter_management_ip(TestDataDevices.management_ip)
        devicespage.click_manufacturer()
        action = ActionChains(self.driver)
        action.send_keys("d").send_keys(Keys.ENTER).perform()
        time.sleep(2)
        try:
            devicespage.click_model()
        except NoSuchElementException:
            devicespage.click_model()
        try:
            action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
        except NoSuchElementException:
            action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
        devicespage.click_datacenter()
        action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
        devicespage.enter_size(TestDataDevices.size)
        devicespage.click_collector()
        action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
        devicespage.click_submit_button()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to add firewall"
        time.sleep(2)
        devicespage.enter_search_devices(TestDataDevices.name)
        time.sleep(1)
        try:
            devicespage.click_horizontal_dots_menu()
        except (NoSuchElementException, StaleElementReferenceException, ElementClickInterceptedException):
            devicespage.click_horizontal_dots_menu()

        try:
            devicespage.click_edit_button()
        except NoSuchElementException:
            devicespage.click_edit_button()
        time.sleep(1)

        try:
            devicespage.enter_asset_tag(TestDataDevices.asset_tag)
        except NoSuchElementException:
            devicespage.enter_asset_tag(TestDataDevices.asset_tag)
        devicespage.click_submit_button()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to update firewall"
        time.sleep(2)
        try:
            devicespage.click_support_ticket_icon()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            devicespage.click_support_ticket_icon()
        devicespage.enter_description(TestDataDevices.description)
        basepage.scroll_to_bottom()
        time.sleep(2)
        create_button = devicespage.get_create_ticket_button()
        action.move_to_element(create_button).click().perform()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to create ticket"
        time.sleep(2)
        try:
            devicespage.click_horizontal_dots_menu()
        except (NoSuchElementException, StaleElementReferenceException, ElementClickInterceptedException):
            devicespage.click_horizontal_dots_menu()
        devicespage.click_alert_notification_icon()
        devicespage.enter_username_email(TestDataDevices.username_email)
        action.send_keys(Keys.ENTER).perform()
        devicespage.click_submit_button()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to set alert notification"
        time.sleep(1)
        devicespage.click_on_created_device()
        devicespage.click_edit_icon()
        devicespage.enter_serial_number(TestDataDevices.serial_number)
        devicespage.click_update_button()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to update firewall from details page"
        time.sleep(2)
        firewall_list = devicespage.get_firewall_list()
        action.move_to_element(firewall_list).click().perform()
        try:
            devicespage.click_horizontal_dots_menu()
        except (NoSuchElementException, StaleElementReferenceException, ElementClickInterceptedException):
            devicespage.click_horizontal_dots_menu()
        devicespage.click_delete_icon()
        devicespage.click_yes_option()
        assert devicespage.verify_alert_msg().is_displayed(), f"Failed to delete firewall"



