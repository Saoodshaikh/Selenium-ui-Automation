import pytest
from selenium.common import StaleElementReferenceException, ElementClickInterceptedException, NoSuchElementException
from selenium.webdriver import ActionChains, Keys
from Pages.base_page import BasePage
from Pages.home_page import HomePage
from Pages.datacentre_page import DatacentrePage
from Pages.private_cloud import PrivateCloudPage
from Tests.base_test import BaseTest
from TestData.test_data_datacentre import TestDataDatacentre
from TestData.test_data_private_cloud import TestPrivateCloud
import time
from selenium.webdriver.common.keys import Keys
# from Tests.cloud_utils import add_vmware_vcentre_cloud_details


class TestDatacentre(BaseTest):

    def test_datacentre_page_validation(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        try:
            homepage.click_unitycloud_option()
        except NoSuchElementException:
            homepage.click_unitycloud_option()
        homepage.click_datacentre_option()
        time.sleep(1)
        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.organisation_name, 25)
        try:
            assert datacentrepage.verify_organisation_name().is_displayed(), f"Organisation name is not displayed"
        except NoSuchElementException:
            assert datacentrepage.verify_organisation_name().is_displayed(), f"Organisation name is not displayed"
        datacentrepage.wait_for_element_visible(datacentrepage.add_cabinet_button, 25)
        assert datacentrepage.verify_add_cabinet_button().is_displayed(), f"Add Cabinet button is not displaye"

    def test_add_dc(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.datacentre_menu, 20)
        try:

            datacentrepage.click_datacentre_menu_icon()
        except (StaleElementReferenceException, NoSuchElementException):
            datacentrepage.click_datacentre_menu_icon()
        datacentrepage.click_add_datacentre_button()
        basepage.wait_for_element_visible(datacentrepage.datacentre_name, 10)
        datacentrepage.click_datacentre_name()
        datacentrepage.enter_datacentre_name(TestDataDatacentre.datacentre_name)
        basepage.wait_for_element_clickable(datacentrepage.datacentre_location, 10)
        datacentrepage.click_datacentre_location()
        datacentrepage.enter_datacentre_location(TestDataDatacentre.datacentre_location)
        time.sleep(1)
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_submit_button()
        datacentrepage.refresh()
        assert datacentrepage.verify_add_cabinet_button().is_displayed(), f"Cabinet button is not Displayed"

    def test_add_cabinet_and_manage_panel(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.datacentre, 20)
        homepage.click_datacentre_option()

        datacentrepage = DatacentrePage(self.driver)
        try:
            datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 15)
            datacentrepage.wait_for_element_visible(datacentrepage.add_cabinet_button, 30)
            datacentrepage.click_data_centre_list()
        except ElementClickInterceptedException:
            datacentrepage.click_data_centre_list()

        try:
            time.sleep(1)
            datacentrepage.wait_for_element_visible(datacentrepage.add_cabinet_button, 15)
            datacentrepage.click_add_cabinet()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            datacentrepage.click_add_cabinet()
        try:
            datacentrepage.click_cabinet_name()
        except NoSuchElementException:
            datacentrepage.click_cabinet_name()

        datacentrepage.enter_cabinet_name(TestDataDatacentre.cabinet_name)
        try:
            datacentrepage.click_cabinet_size()
            datacentrepage.enter_cabinet_size(TestDataDatacentre.cabinet_size)
        except (StaleElementReferenceException, ElementClickInterceptedException):
            datacentrepage.click_cabinet_size()
            datacentrepage.enter_cabinet_size(TestDataDatacentre.cabinet_size)

        datacentrepage.click_cabinet_model()
        datacentrepage.enter_cabinet_model(TestDataDatacentre.model_name)
        datacentrepage.click_cabinet_renewal_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.wait_for_element_clickable(datacentrepage.cabinet_cost, 5)
        datacentrepage.click_cabinet_cost()
        datacentrepage.enter_cabinet_cost(TestDataDatacentre.cabinet_cost)
        datacentrepage.click_on_tag()
        datacentrepage.enter_cabinet_tag(TestDataDatacentre.enter_tag)
        datacentrepage.wait_for_element_clickable(datacentrepage.click_submit, 5)
        datacentrepage.click_submit_button()

        assert len(datacentrepage.cabinet_list_name) > 0, f"No AutomationCab is found"
        assert datacentrepage.verify_cabinet_list_page().is_displayed(), f"Cabinet is not added "
        log.info("Cabinet Created successfully")
        time.sleep(1)
        try:
            datacentrepage.click_cancel_pop_up()
            datacentrepage.wait_for_element_visible(datacentrepage.cabinet_list_name, 20)

            datacentrepage.click_on_created_cabinet()
        except (StaleElementReferenceException,ElementClickInterceptedException):
            datacentrepage.click_on_created_cabinet()
        datacentrepage.wait_for_element_visible(datacentrepage.cancel_button, 20)
        datacentrepage.click_cancel_button()

        try:
            datacentrepage.wait_for_element_visible(datacentrepage.cabinet_list_name, 10)
            if datacentrepage.verify_cabinet_list_page():
                datacentrepage.click_manage_panel_icon()
                datacentrepage.click_add_panel_button()
                datacentrepage.click_device_category_dropdown()
                action = ActionChains(self.driver)
                action.send_keys(Keys.ARROW_DOWN)
                action.send_keys(Keys.ENTER)
                action.perform()
                datacentrepage.wait_for_element_clickable(datacentrepage.panel_name,5)
                datacentrepage.click_panel_name()
                datacentrepage.enter_panel_name(TestDataDatacentre.panel_name)
                datacentrepage.click_panel_position()
                datacentrepage.enter_panel_position(TestDataDatacentre.panel_position)
                datacentrepage.click_panel_size()
                datacentrepage.enter_panel_size(TestDataDatacentre.panel_size)
                datacentrepage.click_save_button()
                assert datacentrepage.verify_created_panel_by_name().is_displayed(), f"Created Panel not found"
            else:
                log.info("No Cabinet is found")
        except Exception as e:
            log.error(f"An unexpected error occurred: {str(e)}")
            raise
        time.sleep(1)
        datacentrepage.click_edit_button()
        datacentrepage.click_device_category_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_panel_name()
        datacentrepage.enter_panel_name(TestDataDatacentre.edit_panel_name)
        datacentrepage.click_panel_position()
        datacentrepage.enter_panel_position(TestDataDatacentre.panel_position)
        datacentrepage.click_panel_size()
        datacentrepage.enter_panel_size(TestDataDatacentre.panel_size)
        datacentrepage.click_save_button()
        assert datacentrepage.verify_edited_panel_name().is_displayed(), f"Edited panel not found"
        time.sleep(1)
        datacentrepage.click_delete_panel_button()
        datacentrepage.click_cancel_delete_panel()
        datacentrepage.wait_for_element_clickable(datacentrepage.delete_panel_button, 10)
        datacentrepage.click_delete_panel_button()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_delete_pop_up_message().is_displayed(), "Panel is not deleted"

        try:
            datacentrepage.wait_for_element_clickable(datacentrepage.cancel_pop_up, 15)
            datacentrepage.click_cancel_pop_up()
            datacentrepage.click_cancel_pop_up()

            datacentrepage.click_cancel_manage_panel()
        except ElementClickInterceptedException:
            datacentrepage.click_cancel_manage_panel()
        try:
            if datacentrepage.verify_cabinet_list_page():
                datacentrepage.click_search_cabinet_keyword()
                datacentrepage.enter_search_cabinet_keyword(TestDataDatacentre.search_cabinet_name)
                log.info("Cabinet by search keyword is fetching succesfully")
            else:
                log.info("No associated Cabinets were found.")
        except NoSuchElementException:
            datacentrepage.click_search_cabinet_keyword()
            datacentrepage.enter_search_cabinet_keyword(TestDataDatacentre.search_cabinet_name)

    def test_create_support_ticket_for_cabinet(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 20)
        datacentrepage.wait_for_element_visible(datacentrepage.add_cabinet_button, 20)
        datacentrepage.click_data_centre_list()
        try:

            if datacentrepage.verify_cabinet_list_page():
                datacentrepage.click_create_ticket_button()
            else:
                log.info("Cabinet not found")
        except NoSuchElementException:
            pytest.fail("There should be have atleast one cabinet for create ticket")
        datacentrepage.wait_for_element_visible(datacentrepage.select_priority, 10)
        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        time.sleep(1)
        datacentrepage.click_add_ticket_button()
        datacentrepage.wait_for_element_present(datacentrepage.success_message, 10)
        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

    """ All test cases related to PDU is defined below"""

    def test_add_pdu(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_clickable(datacentrepage.data_centre_list_name, 20)
        datacentrepage.wait_for_element_visible(datacentrepage.add_cabinet_button, 15)
        try:
            datacentrepage.click_data_centre_list()
        except ElementClickInterceptedException:
            datacentrepage.click_data_centre_list()
        time.sleep(2)
        try:
            datacentrepage.click_pdu_page()
        except ElementClickInterceptedException:
            datacentrepage.click_pdu_page()
        datacentrepage.wait_for_element_visible(datacentrepage.add_pdu_button, 25)
        datacentrepage.click_add_pdu_button()
        datacentrepage.click_pdu_name()
        datacentrepage.enter_pdu_name(TestDataDatacentre.pdu_name)
        datacentrepage.select_manufacturer_dropdown()
        action = ActionChains(self.driver)
        for _ in range(3):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.select_pdu_model_dropdown()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.wait_for_element_present(datacentrepage.pdu_type, 10)
        datacentrepage.select_pdu_type_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.select_pdu_power_circuit_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.click_pdu_sockets()
        datacentrepage.enter_pdu_socket(TestDataDatacentre.pdu_socket_number)
        datacentrepage.wait_for_element_visible(datacentrepage.select_cabinet,10)

        datacentrepage.select_cabinet_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.click_pdu_size()
        datacentrepage.enter_pdu_size(TestDataDatacentre.pdu_size)
        datacentrepage.click_management_ip()
        datacentrepage.enter_management_ip(TestDataDatacentre.management_ip)
        datacentrepage.select_pdu_collector()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.click_pdu_submit_button()
        datacentrepage.wait_for_element_visible(datacentrepage.message_alert, 30)
        assert datacentrepage.verify_success_pop_up_message().is_displayed(), f"pdu added not succesfully"
        datacentrepage.wait_for_element_visible(datacentrepage.pdu_list_name, 30)
        assert datacentrepage.verify_created_pdu_list().is_displayed(), f" pdu not found "

        time.sleep(1)
        try:
            datacentrepage.click_on_created_pdu()
        except StaleElementReferenceException:
            datacentrepage.click_on_created_pdu()
        datacentrepage.click_update_icon()
        datacentrepage.click_pdu_name()
        datacentrepage.enter_pdu_name(TestDataDatacentre.update_pdu_name)
        datacentrepage.click_update_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), f"PDU updated not successfully"
        time.sleep(1)
        datacentrepage.make_scroll_up_page()
        try:
            datacentrepage.click_back_button()
        except ElementClickInterceptedException:
            datacentrepage.click_back_button()
            log.info(" The button was not found")

        assert datacentrepage.verify_created_pdu_list(), f"The page is not found"

        datacentrepage.wait_for_element_present(datacentrepage.pdu_info_icon,5)
        datacentrepage.click_pdu_info_button()
        datacentrepage.verify_pdu_info_name()
        datacentrepage.close_pdu_info_button()

        datacentrepage.wait_for_element_visible(datacentrepage.configure_socket_mapping, 10)
        datacentrepage.click_configure_socket_mapping()
        datacentrepage.click_close_configure_socket()
        time.sleep(1)
        datacentrepage.click_configure_socket_mapping()
        datacentrepage.click_submit_button()
        time.sleep(1)
        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Socket mapping not added succesfully"

    def test_add_alert_notification_and_search_keyword(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 20)
        datacentrepage.click_data_centre_list()
        datacentrepage.wait_for_element_visible(datacentrepage.pdu_page, 10)
        datacentrepage.click_pdu_page()
        datacentrepage.wait_for_element_visible(datacentrepage.pdu_list_name, 20)
        datacentrepage.verify_created_pdu_list()
        datacentrepage.click_more_action_icon()
        datacentrepage.click_alert_notification_button()
        if datacentrepage.get_enable_notification_alert():
            datacentrepage.click_type_username_or_email()
            time.sleep(1)
            datacentrepage.enter_username_or_email(TestDataDatacentre.username_for_alert)
            action = ActionChains(self.driver)
            for j in range(2):
                action.send_keys(Keys.ARROW_DOWN)
            action.send_keys(Keys.ENTER)
            action.perform()
            time.sleep(1)
            datacentrepage.click_submit_button()
            time.sleep(1)
            datacentrepage.click_cancel_modal_icon()
        else:

            # datacentrepage.get_disable_notification_alert()
            # datacentrepage.click_enable_disable_switch()
            # datacentrepage.click_enable_notification()
            # datacentrepage.wait_for_element_present(datacentrepage.type_username_or_email, 10)
            # datacentrepage.click_type_username_or_email()
            # datacentrepage.enter_username_or_email(TestDataDatacentre.username_for_alert)
            # action = ActionChains(self.driver)
            # for j in range(2):
            #     action.send_keys(Keys.ARROW_DOWN)
            # action.send_keys(Keys.ENTER)
            # action.perform()
            # time.sleep(1)
            if datacentrepage.submit_ticket_button is None:
                time.sleep(1)
                datacentrepage.click_cancel_modal_icon()

        datacentrepage.wait_for_element_clickable(datacentrepage.search_cabinet_keyword, 10)
        # time.sleep(1)
        datacentrepage.click_search_keyword_pdu()
        datacentrepage.enter_search_keyword_pdu(TestDataDatacentre.search_pdu_by_name)

        datacentrepage.click_refresh_button()

    def test_create_support_ticket_for_pdu(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 30)
        datacentrepage.click_data_centre_list()
        datacentrepage.click_pdu_page()
        datacentrepage.verify_created_pdu_list()
        datacentrepage.click_more_action_icon()
        try:
            datacentrepage.click_create_ticket_button()
        except NoSuchElementException:
            datacentrepage.click_create_ticket_button()
        datacentrepage.wait_for_element_visible(datacentrepage.select_priority,10)
        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        datacentrepage.click_add_ticket_button()
        time.sleep(2)
        assert datacentrepage.verify_success_message().is_displayed(), "Couldn't create the Ticket"

    def test_activate_monitoring(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        try:
            homepage = HomePage(self.driver)
            homepage.click_unitycloud_option()
            homepage.click_datacentre_option()

            datacentrepage = DatacentrePage(self.driver)
            datacentrepage.wait_for_element_clickable(datacentrepage.data_centre_list_name, 30)
            datacentrepage.wait_for_element_visible(datacentrepage.add_cabinet_button, 25)
            try:
                datacentrepage.click_data_centre_list()
            except ElementClickInterceptedException:
                datacentrepage.click_data_centre_list()
            datacentrepage.wait_for_element_clickable(datacentrepage.pdu_page,20)
            try:
                datacentrepage.click_pdu_page()
            except ElementClickInterceptedException:
                datacentrepage.click_pdu_page()
            datacentrepage.click_configure_monitoring()
            datacentrepage.click_connection_type()
            time.sleep(1)
            action = ActionChains(self.driver)
            for _ in range(2):
                action.send_keys(Keys.ARROW_DOWN)
            action.send_keys(Keys.ENTER)
            action.perform()

            time.sleep(1)
            datacentrepage.click_snmp_ip()
            datacentrepage.enter_snmp_ip(TestDataDatacentre.snmp_ip)

            datacentrepage.click_snmp_protocol_version()
            for _ in range(2):
                action.send_keys(Keys.ARROW_DOWN)
            action.send_keys(Keys.ENTER)
            action.perform()

            time.sleep(1)
            datacentrepage.click_snmp_string()
            datacentrepage.enter_snmp_string(TestDataDatacentre.snmp_string)

            time.sleep(1)
            datacentrepage.click_templates()
            datacentrepage.click_template_search()
            datacentrepage.enter_snmp_template(TestDataDatacentre.snmp_template)
            datacentrepage.click_snmp_template()

            datacentrepage.click_on_page()
            datacentrepage.click_activated_monitoring()

            assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Couldn't configure monitoring"

            log.info("Test execution completed successfully.")

        except Exception as e:
            log.error(f"An error occurred: {e}")
            raise
        finally:
            log.info("Test execution finished.")

    def test_edit_delete_pdu(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 10)
        try:
            datacentrepage.click_data_centre_list()
        except ElementClickInterceptedException:
            datacentrepage.click_data_centre_list()
        datacentrepage.click_pdu_page()
        datacentrepage.verify_created_pdu_list()
        datacentrepage.click_more_action_icon()
        datacentrepage.click_update_pdu()
        datacentrepage.click_pdu_name()
        datacentrepage.enter_pdu_name(TestDataDatacentre.edit_pdu_name)
        datacentrepage.click_pdu_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), f"PDU updated successfully"
        time.sleep(1)
        datacentrepage.click_more_action_icon()
        datacentrepage.click_destroy_pdu()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), f"PDU deleted successfully"

    def test_edit_delete_cabinet_and_data_centre(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 30)
        time.sleep(2)
        try:
            datacentrepage.click_data_centre_list()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            datacentrepage.click_data_centre_list()
        time.sleep(4)
        try:
            datacentrepage.click_datacentre_menu_icon()
        except ElementClickInterceptedException:
            datacentrepage.click_datacentre_menu_icon()
        datacentrepage.wait_for_element_visible(datacentrepage.edit_data_centre, 15)
        time.sleep(1)
        datacentrepage.edit_data_centres()
        # datacentrepage.click_datacentre_name()
        # datacentrepage.enter_datacentre_name(TestDataDatacentre.edit_data_centre_name)
        # try:
        #     datacentrepage.click_datacentre_location()
        # except ElementClickInterceptedException:
        #     datacentrepage.click_datacentre_location()
        datacentrepage.enter_datacentre_location(TestDataDatacentre.datacentre_location)
        time.sleep(1)
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_submit_button()
        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Datacentre is not updated succesfully"

        datacentrepage.verify_cabinet_list_page()
        datacentrepage.edit_cabinet_data()
        datacentrepage.click_cabinet_name()
        datacentrepage.enter_cabinet_name(TestDataDatacentre.edit_cabinet_data)
        datacentrepage.click_submit_button()
        datacentrepage.wait_for_element_visible(datacentrepage.message_alert,10)
        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Cabinet is not updated succesfully"

        datacentrepage.wait_for_element_visible(datacentrepage.delete_cabinet, 15)
        time.sleep(3)
        try:
            datacentrepage.delete_cabinet_data()
        except ElementClickInterceptedException:
            datacentrepage.delete_cabinet_data()
        datacentrepage.click_confirm_delete()
        assert datacentrepage.verify_delete_pop_up_message().is_displayed(), "Cabinet is not deleted successfully"
        time.sleep(1)
        datacentrepage.click_datacentre_menu_icon()
        datacentrepage.delete_data_centre_data()
        datacentrepage.click_confirm_delete()
        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Datacentre is not deleted succesfully"

    # def test_add_vmware_private_cloud(self):
    #     basepage = BasePage(self.driver)
    #     log = basepage.get_logger()
    #     log.info("Test execution started..")
    #
    #     homepage = HomePage(self.driver)
    #     homepage.click_unitycloud_option()
    #     homepage.click_datacentre_option()
    #
    #     data_centrepage = DatacentrePage(self.driver)
    #     data_centrepage.wait_for_element_visible(data_centrepage.data_centre_list_name, 10)
    #     data_centrepage.click_data_list_name()
    #     data_centrepage.wait_for_element_clickable(data_centrepage.private_cloud_page, 10)
    #     data_centrepage.click_private_cloud_page()
    #     datacentrepage = PrivateCloudPage(self.driver)
    #     try:
    #         click_here_element = datacentrepage.verify_private_cloud_exists()
    #         if click_here_element.is_displayed():
    #             datacentrepage.click_add_private_cloud()
    #         else:
    #             datacentrepage.click_add_private_cloud_icon()
    #             datacentrepage.click_add_private_cloud_from_menu()
    #     except (NoSuchElementException, StaleElementReferenceException):
    #         datacentrepage.click_add_private_cloud_icon()
    #         datacentrepage.click_add_private_cloud_from_menu()
    #     except Exception as e:
    #         log = datacentrepage.get_logger()
    #         log.error(f"An unexpected error occurred: {str(e)}")
    #         raise
    #
    #     datacentrepage.click_cloud_type_dropdown()
    #     datacentrepage.wait_for_element_visible(datacentrepage.select_cloud_type, 10)
    #     action = ActionChains(self.driver)
    #     action.send_keys(Keys.ARROW_DOWN).send_keys(Keys.ENTER).perform()
    #
    #     datacentrepage.click_cloud_name()
    #     datacentrepage.enter_cloud_name(TestPrivateCloud.private_cloud_name_vmware)
    #     datacentrepage.click_host_name()
    #     datacentrepage.enter_host_name(TestPrivateCloud.private_cloud_hostname_vmware)
    #     datacentrepage.click_username()
    #     datacentrepage.enter_username(TestPrivateCloud.username_vmware)
    #     datacentrepage.click_password()
    #     datacentrepage.enter_password(TestPrivateCloud.password_vmware)
    #     datacentrepage.make_scroll_down_page()
    #     datacentrepage.click_resource_name()
    #     datacentrepage.enter_resource_pool_name(TestPrivateCloud.resource_pool_name_vmware)
    #     datacentrepage.select_collector_from_dropdown()
    #     action = ActionChains(self.driver)
    #     action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     datacentrepage.click_submit_button()
    #     datacentrepage.wait_for_element_visible(datacentrepage.success_message, 20)
    #     assert datacentrepage.verify_success_message().is_displayed(), "Vmware Vcentre Created succesfully"
    #     time.sleep(1)
    #     assert datacentrepage.verify_vmware_private_cloud_list().is_displayed(), "Vmware not found"
    #
    #     datacentrepage.click_created_vmware_private_cloud()
    #
    #     assert datacentrepage.verify_vmware_vcentre().is_displayed(), "Vmware Vcentre cloud not found"

    def test_add_vcloud_private_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()
        time.sleep(4)
        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 35)
        try:
            datacentrepage.click_data_list_name()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_clickable(datacentrepage.private_cloud_page, 25)
        datacentrepage.click_private_cloud_page()

        try:
            datacentrepage.make_scroll_up_page()
            click_here_element = datacentrepage.verify_private_cloud_exists()
            if click_here_element.is_displayed():
                datacentrepage.click_add_private_cloud()
            else:
                datacentrepage.click_add_private_cloud_icon()
                datacentrepage.click_add_private_cloud_from_menu()
        except (NoSuchElementException, StaleElementReferenceException):
            datacentrepage.click_add_private_cloud_icon()
            datacentrepage.click_add_private_cloud_from_menu()
        except Exception as e:
            log.error(f"An unexpected error occurred: {str(e)}")
            raise

        datacentrepage.click_cloud_type_dropdown()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(3)
        datacentrepage.click_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.vcloud_cloud_name)
        datacentrepage.click_host_name()
        datacentrepage.enter_host_name(TestPrivateCloud.vcloud_host_name)
        datacentrepage.click_username()
        datacentrepage.enter_username(TestPrivateCloud.vcloud_username)
        datacentrepage.click_password()
        datacentrepage.enter_password(TestPrivateCloud.vcloud_password)
        datacentrepage.click_organisation_name()
        datacentrepage.enter_organisation_name(TestPrivateCloud.organisation_name)
        datacentrepage.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.click_submit_button()

        datacentrepage.wait_for_element_visible(datacentrepage.message_alert, 60)
        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Vcloud Director Created succesfully"

    def test_esxi_private_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.datacentre, 25)
        homepage.click_datacentre_option()
        time.sleep(5)
        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 35)
        try:
            datacentrepage.click_data_list_name()
        except StaleElementReferenceException:
            datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 25)
        datacentrepage.click_private_cloud_page()

        try:
            click_here_element = datacentrepage.verify_private_cloud_exists()
            if click_here_element.is_displayed():
                time.sleep(1)
                datacentrepage.click_add_private_cloud()
            else:
                datacentrepage.click_add_private_cloud_icon()
                datacentrepage.click_add_private_cloud_from_menu()
        except (NoSuchElementException, StaleElementReferenceException):
            datacentrepage.click_add_private_cloud_icon()
            datacentrepage.click_add_private_cloud_from_menu()
        except Exception as e:
            log.error(f"An unexpected error occurred: {str(e)}")
            raise

        datacentrepage.click_cloud_type_dropdown()
        time.sleep(1)
        action = ActionChains(self.driver)
        for _ in range(6):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.esxi_cloud_name)
        datacentrepage.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.click_submit_button()

        datacentrepage.wait_for_element_visible(datacentrepage.message_alert, 25)
        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Esxi Created succesfully"
        # datacentrepage.wait_for_element_clickable(datacentrepage.esxi_private_cloud,10)
        #
        # assert datacentrepage.verify_created_esxi_cloud().is_displayed(), "ESXI cloud not found"
        # try:
        #     datacentrepage.click_on_created_esxi_cloud()
        # except StaleElementReferenceException:
        #     datacentrepage.click_on_created_esxi_cloud()
        # datacentrepage.wait_for_element_visible(datacentrepage.esxi, 25)
        # assert datacentrepage.verify_esxi_cloud().is_displayed(), "ESXI data not found"

    def test_custom_private_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()
        time.sleep(1)

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except StaleElementReferenceException:
            datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()

        try:
            datacentrepage.make_scroll_up_page()
            click_here_element = datacentrepage.verify_private_cloud_exists()
            time.sleep(2)
            if click_here_element.is_displayed():
                time.sleep(3)
                datacentrepage.click_add_private_cloud()
            else:
                time.sleep(3)
                datacentrepage.click_add_private_cloud_icon()
                datacentrepage.click_add_private_cloud_from_menu()
        except (NoSuchElementException, StaleElementReferenceException):
            datacentrepage.click_add_private_cloud_icon()
            datacentrepage.click_add_private_cloud_from_menu()
        except Exception as e:
            log.error(f"An unexpected error occurred: {str(e)}")
            raise

        datacentrepage.click_cloud_type_dropdown()
        time.sleep(1)
        action = ActionChains(self.driver)
        for _ in range(7):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.custom_cloud_name)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Custom Created succesfully"
        assert datacentrepage.verify_created_custom_cloud().is_displayed(), "Custom cloud are not found"

    # def test_add_united_vmware_private_cloud(self):
    #     basepage = BasePage(self.driver)
    #     log = basepage.get_logger()
    #     log.info("Test execution started..")
    #
    #     homepage = HomePage(self.driver)
    #     homepage.click_unitycloud_option()
    #     homepage.wait_for_element_clickable(homepage.datacentre, 10)
    #     homepage.click_datacentre_option()
    #
    #     datacentrepage = PrivateCloudPage(self.driver)
    #     datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 10)
    #     datacentrepage.click_data_list_name()
    #     datacentrepage.wait_for_element_clickable(datacentrepage.private_cloud_page, 20)
    #     datacentrepage.click_private_cloud_page()
    #
    #     try:
    #         click_here_element = datacentrepage.verify_private_cloud_exists()
    #         if click_here_element.is_displayed():
    #             time.sleep(1)
    #             datacentrepage.click_add_private_cloud()
    #         else:
    #             datacentrepage.click_add_private_cloud_icon()
    #             datacentrepage.click_add_private_cloud_from_menu()
    #     except (NoSuchElementException, StaleElementReferenceException):
    #         datacentrepage.click_add_private_cloud_icon()
    #         datacentrepage.click_add_private_cloud_from_menu()
    #     except Exception as e:
    #         log.error(f"An unexpected error occurred: {str(e)}")
    #         raise
    #
    #     datacentrepage.click_cloud_type_dropdown()
    #     action = ActionChains(self.driver)
    #     for _ in range(9):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     datacentrepage.wait_for_element_clickable(datacentrepage.cloud_name, 10)
    #     datacentrepage.click_cloud_name()
    #     datacentrepage.enter_cloud_name(TestPrivateCloud.united_vmware_vcloud)
    #     datacentrepage.click_host_name()
    #     datacentrepage.enter_host_name(TestPrivateCloud.private_cloud_hostname_vmware)
    #     datacentrepage.click_username()
    #     datacentrepage.enter_username(TestPrivateCloud.username_vmware)
    #     datacentrepage.click_password()
    #     datacentrepage.enter_password(TestPrivateCloud.password_vmware)
    #     datacentrepage.click_resource_name()
    #     datacentrepage.enter_resource_pool_name(TestPrivateCloud.resource_pool_name_vmware)
    #     datacentrepage.select_collector_from_dropdown()
    #     action = ActionChains(self.driver)
    #     action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     datacentrepage.click_submit_button()
    #     assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Vmware Vcentre Created succesfully"
    #     # time.sleep(2)
    #     # assert datacentrepage.verify_vmware_private_cloud_list().is_displayed(), "Vmware not found"
    #     #
    #     # datacentrepage.click_created_vmware_private_cloud()
    #     # assert datacentrepage.verify_vmware_vcentre().is_displayed(), "Vmware Vcentre cloud not found"

    def test_vmware_all_pages(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.datacentre, 10)
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(1)
        datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        datacentrepage.click_private_cloud_page()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        datacentrepage.click_created_vmware_private_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.all_devices_page, 10)
        datacentrepage.click_all_devices_page()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine)
        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"
        datacentrepage.click_container_page()

        assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"
        datacentrepage.wait_for_element_visible(datacentrepage.s3_page, 10)
        datacentrepage.click_s3_page()

        assert datacentrepage.verify_s3_page().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.data_base_page, 10)
        datacentrepage.click_database_page()

        assert datacentrepage.verify_database_page().is_displayed(), "Something went wrong"

    def test_vcentre_all_pages(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.datacentre, 25)
        homepage.click_datacentre_option()
        time.sleep(5)
        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.data_centre_list_name, 25)
        datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        datacentrepage.click_private_cloud_page()
        datacentrepage.wait_for_element_visible(datacentrepage.vcentre_cloud, 10)
        datacentrepage.click_created_vcentre_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.all_devices_page, 10)
        datacentrepage.click_all_devices_page()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine, 10)
        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"
        datacentrepage.wait_for_element_visible(datacentrepage.container_page, 10)
        datacentrepage.click_container_page()

        assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"
        datacentrepage.wait_for_element_visible(datacentrepage.s3_page, 10)
        datacentrepage.click_s3_page()

        assert datacentrepage.verify_s3_page().is_displayed(), "Something went wrong"
        datacentrepage.wait_for_element_visible(datacentrepage.data_base_page, 10)
        datacentrepage.click_database_page()

        assert datacentrepage.verify_database_page().is_displayed(), "Something went wrong"

    def test_esxi_all_pages(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(5)
        datacentrepage.click_data_list_name()
        time.sleep(3)
        datacentrepage.click_private_cloud_page()
        try:
            datacentrepage.click_on_created_esxi_cloud()
        except NoSuchElementException:
            datacentrepage.click_on_created_esxi_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.all_devices_page,20)
        time.sleep(3)
        datacentrepage.click_all_devices_page()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine, 20)
        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"
        datacentrepage.wait_for_element_visible(datacentrepage.container_page, 10)
        datacentrepage.click_container_page()

        assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"
        datacentrepage.wait_for_element_visible(datacentrepage.s3_page, 10)
        datacentrepage.click_s3_page()

        assert datacentrepage.verify_s3_page().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.data_base_page,10)
        datacentrepage.click_database_page()

        assert datacentrepage.verify_database_page().is_displayed(), "Something went wrong"

    def test_custom_all_pages(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.datacentre,10)
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(4)
        datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 20)
        datacentrepage.click_private_cloud_page()
        datacentrepage.wait_for_element_visible(datacentrepage.custom, 10)
        datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.all_devices_page, 10)
        datacentrepage.click_all_devices_page()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine,10)
        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"
        datacentrepage.click_container_page()

        assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"
        datacentrepage.click_s3_page()

        assert datacentrepage.verify_s3_page().is_displayed(), "Something went wrong"
        datacentrepage.click_database_page()

        assert datacentrepage.verify_database_page().is_displayed(), "Something went wrong"


    # def test_create_vmware_vm_machine(self):
    #     basepage = BasePage(self.driver)
    #     log = basepage.get_logger()
    #     log.info("Test execution started..")
    #
    #     homepage = HomePage(self.driver)
    #     homepage.click_unitycloud_option()
    #     homepage.wait_for_element_visible(homepage.datacentre, 10)
    #     homepage.click_datacentre_option()
    #
    #     datacentrepage = PrivateCloudPage(self.driver)
    #     time.sleep(1)
    #     datacentrepage.click_data_list_name()
    #     datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
    #     datacentrepage.click_private_cloud_page()
    #     datacentrepage.click_created_vmware_private_cloud()
    #
    #     datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine, 10)
    #     datacentrepage.click_virtual_machine_page()
    #     time.sleep(1)
    #     datacentrepage.click_add_vm_button()
    #
    #     datacentrepage.select_vm_type_dropdown()
    #     action = ActionChains(self.driver)
    #     action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     time.sleep(1)
    #     datacentrepage.click_on_next_button()
    #     datacentrepage.click_vm_name()
    #     datacentrepage.enter_vm_name(TestPrivateCloud.vm_name)
    #     datacentrepage.select_vm_location()
    #     datacentrepage.click_global_vm()
    #     datacentrepage.click_on_next_button()
    #     datacentrepage.click_global_vm()
    #     datacentrepage.click_linux_cluster()
    #     datacentrepage.click_system_vdc()
    #     datacentrepage.click_on_next_button()
    #     datacentrepage.select_storage_and_hard_disk()
    #     datacentrepage.click_on_next_button()
    #
    #     datacentrepage.select_windows_dropdown()
    #     action = ActionChains(self.driver)
    #     for _ in range(2):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     time.sleep(1)
    #
    #     datacentrepage.select_os_version_dropdown()
    #     action = ActionChains(self.driver)
    #     for _ in range(1):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #
    #     datacentrepage.click_on_next_button()
    #     datacentrepage.wait_for_element_visible(datacentrepage.select_new_network, 10)
    #     datacentrepage.select_new_network_dropdown()
    #     action = ActionChains(self.driver)
    #     for _ in range(1):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     datacentrepage.click_on_next_button()
    #     datacentrepage.click_on_submit_button()
    #
    #     assert datacentrepage.verify_success_pop_up_message().is_displayed()


    def test_create_custom_vm(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_visible(homepage.datacentre, 10)
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(1)
        datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        datacentrepage.click_private_cloud_page()
        datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine,10)
        datacentrepage.click_virtual_machine_page()
        datacentrepage.wait_for_element_clickable(datacentrepage.add_custom_button,10)
        datacentrepage.click_add_custom_button()
        datacentrepage.click_vm_name()
        datacentrepage.enter_vm_name(TestPrivateCloud.custom_vm_name)
        datacentrepage.click_management_ip()
        datacentrepage.enter_management_ip(TestPrivateCloud.management_ip)
        datacentrepage.select_custom_os_dropdown()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.click_on_submit_button()
        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Custom VM doesn't create"

    def test_custom_vm_configure_monitor(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_visible(homepage.datacentre, 10)
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(1)
        datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        datacentrepage.click_private_cloud_page()
        datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine, 10)
        datacentrepage.click_virtual_machine_page()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.click_configure_monitoring()
        datacentrepage.click_snmp_string()
        datacentrepage.enter_snmp_string(TestDataDatacentre.custom_vm_snmp_string)
        datacentrepage.click_templates()
        datacentrepage.click_template_search()
        datacentrepage.enter_snmp_template(TestDataDatacentre.snmp_template)
        datacentrepage.click_snmp_template()

        datacentrepage.click_on_page()
        time.sleep(1)
        datacentrepage.click_activated_monitoring()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Couldn't configure"

    def test_create_custom_vm_support_ticket(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_visible(homepage.datacentre, 10)
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(1)
        datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        datacentrepage.click_private_cloud_page()
        datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine, 10)
        datacentrepage.click_virtual_machine_page()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.click_create_ticket_button()
        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        time.sleep(1)
        datacentrepage.click_add_ticket_button()
        datacentrepage.wait_for_element_present(datacentrepage.message_alert, 10)

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

    def test_custom_vm_update_tags(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_visible(homepage.datacentre, 10)
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(1)
        datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page,10)
        datacentrepage.click_private_cloud_page()
        datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine, 10)
        datacentrepage.click_virtual_machine_page()
        datacentrepage.click_update_tags_button()
        datacentrepage.click_enter_new_tags()
        datacentrepage.enter_new_tags_vm(TestPrivateCloud.enter_new_tags)

        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Tags are not created"

    def test_update_custom_vm_delete(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_visible(homepage.datacentre, 10)
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(1)
        datacentrepage.click_data_list_name()
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        datacentrepage.click_private_cloud_page()
        datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.virtual_machine, 10)
        datacentrepage.click_virtual_machine_page()
        datacentrepage.click_more_icon()
        datacentrepage.click_edit_icon()
        datacentrepage.click_vm_name()
        datacentrepage.enter_vm_name(TestPrivateCloud.update_vm_name)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

        time.sleep(1)
        datacentrepage.click_more_icon()
        datacentrepage.click_delete_button()
        datacentrepage.click_cancel_delete()
        datacentrepage.click_more_icon()
        datacentrepage.click_delete_button()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "VM are not deleted"

    def test_custom_cloud_create_support_ticket(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        datacentrepage.click_on_created_custom_cloud()

        datacentrepage = DatacentrePage(self.driver)
        time.sleep(1)
        try:
            datacentrepage.click_create_support_ticket_2()
        except ElementClickInterceptedException:
            datacentrepage.click_create_support_ticket_2()

        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        datacentrepage.click_add_ticket_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

    def test_update_and_delete_custom_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_page, 10)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        try:
            datacentrepage.click_on_created_custom_cloud()
        except NoSuchElementException:
            datacentrepage.click_on_created_custom_cloud()

        time.sleep(1)
        datacentrepage.click_update_custom_cloud_button()
        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_update_cloud_name(TestPrivateCloud.update_custom_cloud_name)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_clickable(datacentrepage.custom_private_cloud, 10)
        try:
            datacentrepage.click_on_created_custom_cloud()
        except ElementClickInterceptedException:
            datacentrepage.click_on_created_custom_cloud()
        time.sleep(1)
        datacentrepage.delete_cloud_button()
        datacentrepage.click_cancel_delete()
        datacentrepage.delete_cloud_button()
        datacentrepage.click_confirm_delete()
        if datacentrepage.verify_error_message().is_displayed():
            assert datacentrepage.verify_error_message().is_displayed(), "Cloud Crated succesfully"
        else:
            assert datacentrepage.verify_success_message().is_displayed(), "Cloud Couldn't deleted "

    def test_create_support_ticket_unity_vcentre_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()


        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        datacentrepage.click_created_united_private_vcloud()
        datacentrepage = DatacentrePage(self.driver)
        time.sleep(1)
        try:
            datacentrepage.click_create_support_ticket_2()
        except ElementClickInterceptedException:
            datacentrepage.click_create_support_ticket_2()

        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        datacentrepage.click_add_ticket_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

    def test_update_and_delete_unity_vcentre_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        time.sleep(1)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        datacentrepage.click_created_united_private_vcloud()

        time.sleep(1)
        datacentrepage.click_update_custom_cloud_button()
        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.update_unity_cloud_name)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

        time.sleep(1)
        try:
            datacentrepage.click_created_united_private_vcloud()
        except ElementClickInterceptedException:
            datacentrepage.click_created_united_private_vcloud()

        datacentrepage.wait_for_element_visible(datacentrepage.delete_button, 10)
        datacentrepage.delete_cloud_button()
        datacentrepage.click_cancel_delete()
        datacentrepage.delete_cloud_button()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_success_message().is_displayed(), "Couldn't deleted"

    def test_create_support_ticket_esxi_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        time.sleep(1)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        datacentrepage.click_on_created_esxi_cloud()
        datacentrepage = DatacentrePage(self.driver)
        time.sleep(1)
        try:
            datacentrepage.click_create_support_ticket_2()
        except ElementClickInterceptedException:
            datacentrepage.click_create_support_ticket_2()

        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        time.sleep(1)
        datacentrepage.click_add_ticket_button()

        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

    def test_update_and_delete_esxi_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        time.sleep(1)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        datacentrepage.click_on_created_esxi_cloud()

        time.sleep(1)
        datacentrepage.click_update_custom_cloud_button()
        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.update_esxi_name)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

        time.sleep(2)
        try:
            datacentrepage.click_on_created_esxi_cloud()
        except ElementClickInterceptedException:
            datacentrepage.click_on_created_esxi_cloud()

        time.sleep(1)
        datacentrepage.delete_cloud_button()
        datacentrepage.click_cancel_delete()
        datacentrepage.delete_cloud_button()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_success_message().is_displayed(), "Couldn't deleted"

    def test_create_support_ticket_vcloud_director_(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        time.sleep(1)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        datacentrepage.click_created_vcentre_cloud()
        datacentrepage = DatacentrePage(self.driver)
        time.sleep(1)
        try:
            datacentrepage.click_create_support_ticket_2()
        except ElementClickInterceptedException:
            datacentrepage.click_create_support_ticket_2()

        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        time.sleep(1)
        datacentrepage.click_add_ticket_button()

        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

    def test_update_and_delete_vcloud_director_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        time.sleep(2)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        datacentrepage.click_created_vcentre_cloud()

        time.sleep(1)
        datacentrepage.click_update_custom_cloud_button()
        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.update_vcloud_name)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

        time.sleep(2)
        try:
            datacentrepage.click_created_vcentre_cloud()
        except ElementClickInterceptedException:
            datacentrepage.click_created_vcentre_cloud()

        time.sleep(1)
        datacentrepage.delete_cloud_button()
        datacentrepage.click_cancel_delete()
        datacentrepage.delete_cloud_button()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_success_message().is_displayed(), "Couldn't deleted"

    def test_create_support_ticket_vmware_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        time.sleep(1)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        datacentrepage.click_created_vmware_private_cloud()
        datacentrepage = DatacentrePage(self.driver)
        time.sleep(1)
        try:
            datacentrepage.click_create_support_ticket_2()
        except ElementClickInterceptedException:
            datacentrepage.click_create_support_ticket_2()

        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        time.sleep(1)
        datacentrepage.click_add_ticket_button()

        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

    def test_update_and_delete_vmware_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_datacentre_option()
        except ElementClickInterceptedException:
            homepage.click_datacentre_option()

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            time.sleep(1)
            datacentrepage.click_data_list_name()
        except ElementClickInterceptedException:
            datacentrepage.click_data_list_name()

        time.sleep(2)
        try:
            datacentrepage.click_private_cloud_page()
        except NoSuchElementException:
            datacentrepage.click_private_cloud_page()
        try:
            datacentrepage.click_created_vmware_private_cloud()
        except ElementClickInterceptedException:
            datacentrepage.click_created_vmware_private_cloud()
        time.sleep(1)
        datacentrepage.click_update_custom_cloud_button()

        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.update_vmware_cloud_name)
        time.sleep(2)
        datacentrepage.make_scroll_down_page()
        datacentrepage.wait_for_element_visible(datacentrepage.submit_button, 10)

        datacentrepage.click_submit_button()
        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

        time.sleep(1)
        try:
            datacentrepage.click_created_vmware_private_cloud()
        except ElementClickInterceptedException:
            datacentrepage.click_created_vmware_private_cloud()

        time.sleep(1)
        datacentrepage.delete_cloud_button()
        datacentrepage.click_cancel_delete()
        datacentrepage.delete_cloud_button()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_success_message().is_displayed(), "Couldn't deleted"































       
                

























































