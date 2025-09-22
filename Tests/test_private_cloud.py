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


class TestPrivateCloudPage(BaseTest):
    # def test_add_vmware_vcentre_cloud_from_cloud_page(self):
    #     basepage = BasePage(self.driver)
    #     log = basepage.get_logger()
    #     log.info("Test execution started..")
    #
    #     homepage = HomePage(self.driver)
    #     homepage.click_unitycloud_option()
    #
    #     homepage.click_private_cloud_page()
    #
    #     datacentrepage = PrivateCloudPage(self.driver)
    #     time.sleep(1)
    #     datacentrepage.click_add_private_cloud_menu_icon_second()
    #     datacentrepage.click_add_private_cloud_from_menu()
    #     datacentrepage.click_cloud_type_dropdown()
    #     time.sleep(1)
    #     action = ActionChains(self.driver)
    #     for _ in range(1):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     time.sleep(1)
    #     try:
    #         datacentrepage.click_cloud_name()
    #     except NoSuchElementException:
    #         datacentrepage.click_cloud_name()
    #
    #     datacentrepage.enter_cloud_name(TestPrivateCloud.private_cloud_name_vmware)
    #     datacentrepage.wait_for_element_clickable(datacentrepage.datacentre_name, 10)
    #     datacentrepage.click_datacentre()
    #     action = ActionChains(self.driver)
    #     for _ in range(1):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     time.sleep(1)
    #     try:
    #         datacentrepage.click_host_name()
    #     except NoSuchElementException:
    #         datacentrepage.click_host_name()
    #     datacentrepage.enter_host_name(TestPrivateCloud.private_cloud_hostname_vmware)
    #     datacentrepage.click_username()
    #     datacentrepage.enter_username(TestPrivateCloud.username_vmware)
    #     datacentrepage.click_password()
    #     datacentrepage.enter_password(TestPrivateCloud.password_vmware)
    #     # datacentrepage.make_scroll_down_page()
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

    def test_add_vcloud_private_cloud_cloud_page(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.wait_for_element_clickable(homepage.unitycloud, 30)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.private_cloud, 30)
        homepage.click_private_cloud_page()
        # time.sleep(1)

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(2)
        datacentrepage.wait_for_element_present(datacentrepage.add_private_cloud_menu_icon_2, 60)
        datacentrepage.click_add_private_cloud_menu_icon_second()
        datacentrepage.wait_for_element_clickable(datacentrepage.add_private_cloud_from_menu, 20)
        try:
            datacentrepage.click_add_private_cloud_from_menu()
        except StaleElementReferenceException:
            datacentrepage.click_add_private_cloud_from_menu()
        datacentrepage.wait_for_element_clickable(datacentrepage.select_cloud_type,10)
        datacentrepage.click_cloud_type_dropdown()
        time.sleep(4)
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(2)
        try:
            datacentrepage.click_cloud_name()
        except ElementClickInterceptedException:
            datacentrepage.click_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.vcloud_cloud_name)
        datacentrepage.click_datacentre()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.wait_for_element_present(datacentrepage.hostname, 20)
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

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Vcloud Director Created succesfully"

    def test_esxi_private_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_present(datacentrepage.add_private_cloud_menu_icon_2, 60)
        try:
            datacentrepage.click_add_private_cloud_menu_icon_second()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            datacentrepage.click_add_private_cloud_menu_icon_second()
        datacentrepage.wait_for_element_present(datacentrepage.add_private_cloud_menu_icon, 60)
        try:
            datacentrepage.click_add_private_cloud_from_menu()
        except NoSuchElementException:
            datacentrepage.click_add_private_cloud_from_menu()

        datacentrepage.wait_for_element_clickable(datacentrepage.select_cloud_type,10)
        try:
            datacentrepage.click_cloud_type_dropdown()
        except ElementClickInterceptedException:
            datacentrepage.click_cloud_type_dropdown()

        time.sleep(4)
        action = ActionChains(self.driver)
        for _ in range(5):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        try:
            datacentrepage.click_cloud_name()
        except ElementClickInterceptedException:
            datacentrepage.click_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.esxi_cloud_name)
        time.sleep(3)
        datacentrepage.click_datacentre()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(
            Keys.ENTER
        )
        action.perform()
        time.sleep(1)
        datacentrepage.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_message().is_displayed(), "Esxi Created succesfully"

    def test_custom_private_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_private_cloud_page()
        time.sleep(1)

        datacentrepage = PrivateCloudPage(self.driver)
        try:
            datacentrepage.click_add_private_cloud_menu_icon_second()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            datacentrepage.click_add_private_cloud_menu_icon_second()

        try:
            datacentrepage.click_add_private_cloud_from_menu()
        except NoSuchElementException:
            datacentrepage.click_add_private_cloud_from_menu()
        datacentrepage.wait_for_element_clickable(datacentrepage.select_cloud_type, 15)
        try:
            datacentrepage.click_cloud_type_dropdown()
        except ElementClickInterceptedException:
            datacentrepage.click_cloud_type_dropdown()
        action = ActionChains(self.driver)
        for _ in range(7):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.custom_cloud_name)
        time.sleep(2)
        datacentrepage.click_datacentre()
        time.sleep(1)
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(
            Keys.ENTER
        )
        action.perform()
        time.sleep(1)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_message().is_displayed(), "Custom Created succesfully"

    # def test_add_united_vmware_private_cloud(self):
    #     basepage = BasePage(self.driver)
    #     log = basepage.get_logger()
    #     log.info("Test execution started..")
    #
    #     homepage = HomePage(self.driver)
    #     homepage.click_unitycloud_option()
    #     time.sleep(1)
    #     homepage.click_private_cloud_page()
    #
    #     datacentrepage = PrivateCloudPage(self.driver)
    #     try:
    #         datacentrepage.click_add_private_cloud_menu_icon_second()
    #     except StaleElementReferenceException:
    #         datacentrepage.click_add_private_cloud_menu_icon_second()
    #
    #     try:
    #         datacentrepage.click_add_private_cloud_from_menu()
    #     except NoSuchElementException:
    #         datacentrepage.click_add_private_cloud_from_menu()
    #
    #     datacentrepage.click_cloud_type_dropdown()
    #     action = ActionChains(self.driver)
    #     for _ in range(9):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #
    #     datacentrepage.click_cloud_name()
    #     datacentrepage.enter_cloud_name(TestPrivateCloud.united_vmware_vcloud)
    #     datacentrepage.click_datacentre()
    #     action = ActionChains(self.driver)
    #     for _ in range(2):
    #         action.send_keys(Keys.ARROW_DOWN)
    #     action.send_keys(Keys.ENTER)
    #     action.perform()
    #     time.sleep(1)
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

    def test_vmware_all_pages(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.wait_for_element_visible(homepage.unitycloud, 15)
        try:
            homepage.click_unitycloud_option()
        except NoSuchElementException:
            homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.private_cloud, 20)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(1)
        datacentrepage.make_scroll_up_page()
        vmware = datacentrepage.verify_vmware_private_cloud_list()
        if vmware:
            datacentrepage.wait_for_element_clickable(datacentrepage.private_cloud_vmware_list, 10)
            datacentrepage.click_created_vmware_private_cloud()
        else:
            datacentrepage.wait_for_element_visible(datacentrepage.more_cloud, 10)
            datacentrepage.click_more_cloud_option()
            datacentrepage.click_created_vmware_private_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.all_devices_page, 15)
        try:
            datacentrepage.click_all_devices_page()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            datacentrepage.click_all_devices_page()

        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"

        # datacentrepage.wait_for_element_visible(datacentrepage.container_page,10)
        # datacentrepage.click_container_page()
        #
        # assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"
        #
        # time.sleep(1)
        # datacentrepage.click_s3_page()
        #
        # assert datacentrepage.verify_s3_page().is_displayed(), "Something went wrong"
        #
        # datacentrepage.wait_for_element_visible(datacentrepage.data_base_page,10)
        # datacentrepage.click_database_page()
        #
        # assert datacentrepage.verify_database_page().is_displayed(), "Something went wrong"

    def test_vcenter_all_pages(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.private_cloud,10)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(1)
        try:
            vcentre = datacentrepage.verify_vcentre_private_cloud()
            if vcentre:
                datacentrepage.click_created_vcentre_cloud()
            else:
                datacentrepage.click_more_cloud_option()
                datacentrepage.click_created_vcentre_cloud()
        except NoSuchElementException:
            log.error('Cloud not found')
        time.sleep(1)
        datacentrepage.click_all_devices_page()

        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.container_page,10)
        datacentrepage.click_container_page()

        assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.s3_page,10)
        datacentrepage.click_s3_page()

        assert datacentrepage.verify_s3_page().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.data_base_page,10)
        datacentrepage.click_database_page()

        assert datacentrepage.verify_database_page().is_displayed(), "Something went wrong"

    def test_esxi_all_pages(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.wait_for_element_present(homepage.unitycloud, 30)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_present(homepage.private_cloud, 25)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_clickable(datacentrepage.esxi_private_cloud, 30)
        try:
            datacentrepage.click_on_created_esxi_cloud()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            datacentrepage.click_on_created_esxi_cloud()
        datacentrepage.wait_for_element_present(datacentrepage.all_devices_page, 25)
        datacentrepage.click_all_devices_page()
        datacentrepage.wait_for_element_present(datacentrepage.vms_page, 15)
        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.container_page,10)
        datacentrepage.click_container_page()

        assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.s3_page)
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
        homepage.wait_for_element_present(homepage.unitycloud, 30)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.private_cloud, 20)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_clickable(datacentrepage.custom,30)
        datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.all_devices_page,20)
        datacentrepage.click_all_devices_page()
        datacentrepage.wait_for_element_present(datacentrepage.vms_page, 20)
        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.container_page,30)
        datacentrepage.click_container_page()

        assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.s3_page, 30)
        datacentrepage.click_s3_page()

        assert datacentrepage.verify_s3_page().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.data_base_page,30)
        datacentrepage.click_database_page()

        assert datacentrepage.verify_database_page().is_displayed(), "Something went wrong"

    def test_united_private_vcentre_all_pages(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(2)
        esxi = datacentrepage.verify_united_private_cloud()
        if esxi:
            datacentrepage.click_created_united_private_vcloud()
        else:
            datacentrepage.click_more_cloud_option()
            datacentrepage.click_created_united_private_vcloud()
        time.sleep(1)
        datacentrepage.click_all_devices_page()
        datacentrepage.wait_for_element_visible(datacentrepage.vms_page,10)
        datacentrepage.click_virtual_machine_page()

        assert datacentrepage.verify_vm_text_in_vm_page().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.container_page,10)
        datacentrepage.click_container_page()

        assert datacentrepage.verify_container_text().is_displayed(), "Something went wrong"

        time.sleep(1)
        datacentrepage.click_s3_page()

        assert datacentrepage.verify_s3_page().is_displayed(), "Something went wrong"

        time.sleep(1)
        datacentrepage.click_database_page()

        assert datacentrepage.verify_database_page().is_displayed(), "Something went wrong"

    def test_create_vmware_vm_machine_cloud_page(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_visible(homepage.private_cloud, 10)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_vcloud_list, 10)
        united_private_cloud = datacentrepage.verify_vmware_private_cloud_list()
        try:
            if united_private_cloud:
                datacentrepage.click_created_vmware_private_cloud()
            else:
                datacentrepage.click_more_cloud_option()
                datacentrepage.click_created_vmware_private_cloud()
        except StaleElementReferenceException:
            if united_private_cloud:
                datacentrepage.click_created_vmware_private_cloud()
            else:
                datacentrepage.click_more_cloud_option()
                datacentrepage.click_created_vmware_private_cloud()

        datacentrepage.wait_for_element_visible(datacentrepage.vms_page, 10)
        datacentrepage.make_scroll_up_page()
        datacentrepage.click_virtual_machine_page()
        datacentrepage.wait_for_element_visible(datacentrepage.create_virtual_machine_button, 10)
        try:
            datacentrepage.click_add_vm_button()
        except ElementClickInterceptedException:
            datacentrepage.click_add_vm_button()

        datacentrepage.select_vm_type_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_on_next_button()
        datacentrepage.click_vm_name()
        datacentrepage.enter_vm_name(TestPrivateCloud.vm_name)
        datacentrepage.select_vm_location()
        datacentrepage.click_global_vm()
        datacentrepage.click_on_next_button()
        datacentrepage.click_global_vm()
        datacentrepage.click_linux_cluster()
        datacentrepage.click_system_vdc()
        datacentrepage.click_on_next_button()
        datacentrepage.select_storage_and_hard_disk()
        datacentrepage.click_on_next_button()

        datacentrepage.select_windows_dropdown()
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        datacentrepage.select_os_version_dropdown()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()

        datacentrepage.click_on_next_button()
        datacentrepage.wait_for_element_visible(datacentrepage.select_new_network, 10)
        datacentrepage.select_new_network_dropdown()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.click_on_next_button()
        datacentrepage.click_on_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed()

    def test_create_custom_vm(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.private_cloud, 10)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.custom_private_cloud, 20)
        try:
            datacentrepage.click_on_created_custom_cloud()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.vms_page, 10)
        datacentrepage.click_virtual_machine_page()
        datacentrepage.wait_for_element_visible(datacentrepage.add_custom_button,10)
        try:
            datacentrepage.click_add_custom_button()
        except ElementClickInterceptedException:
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
        homepage.wait_for_element_visible(homepage.private_cloud, 10)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.custom_private_cloud, 20)
        try:
            datacentrepage.click_on_created_custom_cloud()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.vms_page, 10)
        datacentrepage.click_virtual_machine_page()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.configure_monitoring, 10)
        datacentrepage.click_search_keyword_vm()
        datacentrepage.enter_created_vm_name(TestPrivateCloud.custom_vm_name_search)
        time.sleep(2)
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
        homepage.wait_for_element_visible(homepage.private_cloud, 10)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.custom_private_cloud, 20)
        try:
            datacentrepage.click_on_created_custom_cloud()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.vms_page, 10)
        datacentrepage.click_virtual_machine_page()

        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.create_ticket_button, 10)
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
        homepage.wait_for_element_visible(homepage.private_cloud, 10)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.custom_private_cloud, 20)
        try:
            datacentrepage.click_on_created_custom_cloud()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.vms_page, 10)
        try:
            datacentrepage.click_virtual_machine_page()
        except ElementClickInterceptedException:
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
        homepage.wait_for_element_visible(homepage.private_cloud, 10)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.custom_private_cloud, 15)
        try:
            datacentrepage.click_on_created_custom_cloud()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            datacentrepage.click_on_created_custom_cloud()
        datacentrepage.wait_for_element_visible(datacentrepage.vms_page, 20)
        datacentrepage.click_virtual_machine_page()
        datacentrepage.click_more_icon()
        datacentrepage.click_edit_icon()
        datacentrepage.click_vm_name()
        datacentrepage.enter_vm_name(TestPrivateCloud.update_vm_name)
        time.sleep(1)
        datacentrepage.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

        time.sleep(2)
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
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)

        datacentrepage.wait_for_element_visible(datacentrepage.custom_private_cloud, 15)
        try:
            datacentrepage.click_on_created_custom_cloud()
        except ElementClickInterceptedException:
            datacentrepage.click_on_created_custom_cloud()
        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.create_support_ticket_button_2, 10)
        try:
            datacentrepage.click_create_support_ticket_2()
        except ElementClickInterceptedException:
            datacentrepage.click_create_support_ticket_2()

        time.sleep(1)


        try:
            datacentrepage.click_write_description()
        except ElementClickInterceptedException:
            datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        time.sleep(1)

        datacentrepage.wait_for_element_visible(datacentrepage.create_ticket_button, 10)
        datacentrepage.click_add_ticket_button()
        datacentrepage.wait_for_element_visible(datacentrepage.success_message)
        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

    def test_update_and_delete_custom_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        homepage.wait_for_element_clickable(homepage.private_cloud, 10)
        homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.custom_private_cloud, 10)
        try:
            datacentrepage.click_on_created_custom_cloud()
        except (NoSuchElementException, StaleElementReferenceException):
            datacentrepage.click_on_created_custom_cloud()
        time.sleep(2)
        try:
            datacentrepage.click_update_custom_cloud_button()
        except ElementClickInterceptedException:
            datacentrepage.click_update_custom_cloud_button()

        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_update_cloud_name(TestPrivateCloud.update_custom_cloud_name)
        datacentrepage.click_submit_button()
        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"
        datacentrepage.click_close_success_message()
        time.sleep(1)
        try:
            datacentrepage.delete_cloud_button()
        except ElementClickInterceptedException:
            datacentrepage.delete_cloud_button()

        datacentrepage.click_cancel_delete()
        datacentrepage.delete_cloud_button()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

    def test_create_support_ticket_unity_vcentre_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.united_private_vcloud, 10)
        try:
            datacentrepage.click_created_united_private_vcloud()
        except ElementClickInterceptedException:
            datacentrepage.click_created_united_private_vcloud()
        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.create_support_ticket_button_2, 15)
        try:
            datacentrepage.click_create_support_ticket_2()
        except ElementClickInterceptedException:
            datacentrepage.click_create_support_ticket_2()

        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        datacentrepage.click_add_ticket_button()
        datacentrepage.wait_for_element_visible(datacentrepage.success_message, 15)
        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

    def test_update_and_delete_unity_vcentre_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(3)
        try:
            datacentrepage.click_created_united_private_vcloud()
        except ElementClickInterceptedException:
            datacentrepage.click_created_united_private_vcloud()

        time.sleep(2)
        try:
            datacentrepage.click_update_custom_cloud_button()
        except ElementClickInterceptedException:
            datacentrepage.click_update_custom_cloud_button()

        time.sleep(2)
        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.make_scroll_down_page()
        datacentrepage.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        datacentrepage.click_submit_button()
        datacentrepage.wait_for_element_visible(datacentrepage.success_message, 15)
        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

        datacentrepage.click_close_success_message()
        time.sleep(3)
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
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.esxi_private_cloud, 10)
        try:
            datacentrepage.click_on_created_esxi_cloud()
        except ElementClickInterceptedException:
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
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.esxi_private_cloud, 10)
        try:
            datacentrepage.click_on_created_esxi_cloud()
        except ElementClickInterceptedException:
            datacentrepage.click_on_created_esxi_cloud()
        time.sleep(2)
        try:
            datacentrepage.click_update_custom_cloud_button()
        except ElementClickInterceptedException:
            datacentrepage.click_update_custom_cloud_button()
        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.update_esxi_name)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

        datacentrepage.click_close_success_message()
        time.sleep(2)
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
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_vcloud_list,10)
        datacentrepage.click_created_vcentre_cloud()
        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.create_support_ticket_button_2, 10)
        try:
            datacentrepage.click_create_support_ticket_2()
        except ElementClickInterceptedException:
            datacentrepage.click_create_support_ticket_2()

        datacentrepage.click_write_description()
        datacentrepage.enter_write_description(TestDataDatacentre.write_description)
        datacentrepage.wait_for_element_clickable(datacentrepage.submit_ticket_button, 10)
        datacentrepage.click_add_ticket_button()

        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

    def test_update_and_delete_vcloud_director_cloud(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started..")

        homepage = HomePage(self.driver)
        homepage.click_unitycloud_option()
        try:
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_clickable(datacentrepage.private_cloud_vcloud_list, 10)
        datacentrepage.click_created_vcentre_cloud()

        time.sleep(1)
        try:
            datacentrepage.click_update_custom_cloud_button()
        except ElementClickInterceptedException:
            datacentrepage.click_update_custom_cloud_button()

        datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.update_vcloud_name)
        datacentrepage.click_submit_button()

        assert datacentrepage.verify_success_pop_up_message().is_displayed(), "Something went wrong"

        time.sleep(1)
        try:
            datacentrepage.delete_cloud_button()
        except ElementClickInterceptedException:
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
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()

        datacentrepage = PrivateCloudPage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.private_cloud_vmware_list, 10)
        datacentrepage.click_created_vmware_private_cloud()
        datacentrepage = DatacentrePage(self.driver)
        datacentrepage.wait_for_element_visible(datacentrepage.create_support_ticket_button_2, 10)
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
            homepage.click_private_cloud_page()
        except ElementClickInterceptedException:
            homepage.click_private_cloud_page()
        datacentrepage = PrivateCloudPage(self.driver)
        time.sleep(2)
        try:
            datacentrepage.click_created_vmware_private_cloud()
        except ElementClickInterceptedException:
            datacentrepage.click_created_vmware_private_cloud()
            time.sleep(2)
        try:
            datacentrepage.click_update_custom_cloud_button()
        except ElementClickInterceptedException:
            datacentrepage.click_update_custom_cloud_button()
        try:
            datacentrepage.wait_for_element_visible(datacentrepage.select_collector, 10)
            datacentrepage.click_update_custom_cloud_name()
        except ElementClickInterceptedException:
            datacentrepage.click_update_custom_cloud_name()
        datacentrepage.enter_cloud_name(TestPrivateCloud.update_vmware_cloud_name)
        datacentrepage.make_scroll_down_page()
        datacentrepage.wait_for_element_visible(datacentrepage.submit_button, 10)
        datacentrepage.select_collector_from_dropdown()
        action = ActionChains(self.driver)
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        datacentrepage.click_submit_button()
        assert datacentrepage.verify_success_message().is_displayed(), "Something went wrong"

        datacentrepage.wait_for_element_visible(datacentrepage.close_success_message, 10)
        datacentrepage.click_close_success_message()
        time.sleep(2)
        try:
            datacentrepage.delete_cloud_button()
        except StaleElementReferenceException:
            datacentrepage.delete_cloud_button()

        datacentrepage.click_cancel_delete()
        datacentrepage.delete_cloud_button()
        datacentrepage.click_confirm_delete()

        assert datacentrepage.verify_success_message().is_displayed(), "Couldn't deleted"








