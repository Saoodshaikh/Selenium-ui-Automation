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
from Pages.infracture_page import InfrastructurePage
from TestData.test_data_public_cloud import TestPublicCloud
from TestData.test_data_integration import TestIntegration
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


class TestInfrastructurePage(BaseTest):
    def test_infrastructure_page(self):
        base_page = BasePage(self.driver)
        page = base_page.get_logger()
        page.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_infrastructure_page()

        infrastructure = InfrastructurePage(self.driver)
        infrastructure.wait_for_element_visible(infrastructure.data_centre_widget, 25)

        assert infrastructure.verify_data_centre_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.cabinet_widget, 25)
        assert infrastructure.verify_cabinet_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.alerts_widget, 25)
        assert infrastructure.verify_alerts_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.total_resources, 25)
        assert infrastructure.verify_total_resources_widget().is_displayed(), "widget not found"

        infrastructure.wait_for_element_present(infrastructure.total_devices, 25)
        assert infrastructure.verify_total_devices_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.private_cloud_widget, 25)
        assert infrastructure.verify_private_cloud_widget().is_displayed(), "Widget not found"
        infrastructure.scroll_to_bottom()

        infrastructure.wait_for_element_present(infrastructure.public_cloud_widget, 25)
        assert infrastructure.verify_public_cloud_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.infrastructure_device_status, 25)
        assert infrastructure.verify_infrastructure_device_status_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.top_10_alerts, 25)
        assert infrastructure.verify_top_alerts_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_visible(infrastructure.total_cost_widget, 25)
        assert infrastructure.verify_total_cost_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.data_centre_cost_widget, 25)
        assert infrastructure.verify_data_centre_cost_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.cloud_cost_widget, 25)
        assert infrastructure.verify_cloud_cost_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.trailing_twelve_months_dc, 25)
        assert infrastructure.verify_trailing_twelve_month_dc().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.trailing_twelve_months_public_cloud, 25)
        assert infrastructure.verify_trailing_twelve_month_public_cloud().is_displayed(), "Widget not found"

        # infrastructure.wait_for_element_present(infrastructure.alerts_trend_widget, 70)
        # assert infrastructure.verify_alerts_trends_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.alerts_by_dc_clouds_devices_widgets, 60)
        assert infrastructure.verify_alerts_dc_cloud_devices_widgets().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.raw_events_widget,60)
        assert infrastructure.verify_raw_events_widgets().is_displayed(), "Widget not found"

    def test_total_devices(self):
        base_page = BasePage(self.driver)
        page = base_page.get_logger()
        page.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_infrastructure_page()

        infrastructure = InfrastructurePage(self.driver)
        infrastructure.wait_for_element_visible(infrastructure.network_widget, 25)
        assert infrastructure.verify_network_widget().is_displayed(), "Unable to found widget"

        infrastructure.wait_for_element_present(infrastructure.compute_widget, 25)
        assert infrastructure.verify_compute_widget().is_displayed(), "Unable to found Widget"

        infrastructure.wait_for_element_present(infrastructure.storage_widget, 25)
        assert infrastructure.verify_storage_widget().is_displayed(), "Unable to found storage"

        infrastructure.wait_for_element_present(infrastructure.data_base_widget, 25)
        assert infrastructure.verify_data_base_widget().is_displayed(), "Unable to found widget"

        infrastructure.wait_for_element_present(infrastructure.other_widget, 25)
        assert infrastructure.verify_other_widget().is_displayed(), "unable to found widget"

    def test_network_tab(self):
        base_page = BasePage(self.driver)
        page = base_page.get_logger()
        page.info("Test Execution started")

        home_page = HomePage(self.driver)
        home_page.click_unitycloud_option()
        home_page.click_infrastructure_page()

        infrastructure = InfrastructurePage(self.driver)
        infrastructure.wait_for_element_present(infrastructure.network_tab, 25)
        time.sleep(5)
        try:
            infrastructure.click_network_tab()
        except (ElementNotInteractableException, NoSuchElementException, ElementClickInterceptedException):
            infrastructure.click_network_tab()

        infrastructure.wait_for_element_present(infrastructure.total_devices_status, 25)
        assert infrastructure.verify_total_devices_status_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.firewall_lb_switches, 25)
        assert infrastructure.verify_firewalls_lb_switches().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.status_by_group, 25)
        assert infrastructure.verify_status_by_group_widget().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_visible(infrastructure.cisco_manuf, 25)
        assert infrastructure.verify_cisco_manufacturer().is_displayed(), "widget not found"

        # infrastructure.click_cisco_manuf()
        #
        # infrastructure.wait_for_element_present(infrastructure.ws_model, 25)
        # assert infrastructure.verify_ws_model().is_displayed(), "widget not found"

        infrastructure.wait_for_element_present(infrastructure.events_by_severity, 45)
        assert infrastructure.verify_events_by_severity().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.total_events, 25)
        assert infrastructure.verify_total_events().is_displayed(), "widget not found"

        # infrastructure.wait_for_element_present(infrastructure.top_10_cpu_utilisation, 25)
        # assert infrastructure.verify_top_10_cpu_utilisation().is_displayed(), "Widget not found"
        infrastructure.scroll_to_bottom()

        infrastructure.wait_for_element_present(infrastructure.top_10_memory_utilisation, 25)
        assert infrastructure.verify_top_10_memory_utilisation().is_displayed(), "Widget not found"

        infrastructure.wait_for_element_present(infrastructure.alerts_details, 25)
        assert infrastructure.verify_alerts_details_widget().is_displayed(), "Widget not found"






