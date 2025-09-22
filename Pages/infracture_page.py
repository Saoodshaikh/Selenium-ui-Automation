import time
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")
from selenium.common import InvalidElementStateException, ElementClickInterceptedException, NoSuchElementException


class InfrastructurePage(BasePage):

    """ All Locator related to Infracture page"""
    data_centre_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']/main[@class='main']"
                                    "/div/infrastructure/div[2]/div[1]/div[1]/div[1]")
    cabinet_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']"
                                "/main[@class='main']/div/infrastructure/div[2]/div[2]/div[1]/div[1]")
    alerts_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']"
                               "/main[@class='main']/div/infrastructure/div[2]/div[3]/div[1]/div[1]")
    total_resources = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']"
                                 "/main[@class='main']/div/infrastructure/div"
                                 "[@class='row mx-0 my-2']/div[4]/div[1]/div[1]")
    total_devices = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']/main[@class='main']/div/infrastructure/"
                               "div[@class='row mx-0']/div[@class='pr-0 col-4']"
                               "/div[@class='card round-edge equalize-card mb-0']/div[1]")
    private_cloud_widget = (By.XPATH, "//div[@class='card-body px-1 py-0 mt--1']")
    public_cloud_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']"
                                     "/main[@class='main']/div/infrastructure/"
                                     "div[@class='row mx-0']/div[3]/div[1]/div[1]")
    infrastructure_device_status = (By.XPATH, "//div[@class='pr-0 col-4 mt-2']//div[@class='card-body p-0']")
    top_10_alerts = (By.XPATH, "//div[@class='card-header d-flex justify-content-between "
                               "align-items-center bg-white py-2']")
    total_cost_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']"
                                          "/main[@class='main']/div/infrastructure/div[@class='row mx-0 my-2']"
                                          "/div[@class='col-2 pr-0']/div[@class='card bg-transparent "
                                          "border-0 mb-0 equalize-card']/div[@class='card-body"
                                          " p-0 d-flex flex-column justify-content-between']/div[1]/div[1]")
    data_centre_cost_widget = (By.XPATH, "//div[@class='card-body d-flex flex-column px-2']")
    cloud_cost_widget = (By.XPATH, "//body/app-root/app-main[@class='ng-star-inserted']"
                                   "/div[@class='app-body']/main[@class='main']"
                                   "/div/infrastructure[@class='ng-star-inserted']/div[@class='row mx-0 my-2']"
                                   "/div[@class='col-2 pr-0']/"
                                   "div[@class='card bg-transparent border-0 mb-0 equalize-card']"
                                   "/div[@class='card-body p-0 d-flex flex-column justify-content-between']"
                                   "/div[3]/div[1]")
    trailing_twelve_months_dc = (By.XPATH, "//div[@class='pr-0 col-5']//div[@class='card-body p-1']")
    trailing_twelve_months_public_cloud = (By.XPATH, "//div[@class='col-5 pr-0 ng-star-inserted']"
                                                     "//canvas[@class='chartjs-render-monitor ng-star-inserted']")
    alerts_trend_widget = (By.XPATH, "//div[@class='w-60']//div//canvas[@class='chartjs-render-monitor']")
    alerts_by_dc_clouds_devices_widgets = (By.XPATH, "//div[@class='ng-star-inserted']"
                                                     "//canvas[@class='chartjs-render-monitor ng-star-inserted']")
    raw_events_widget = (By.XPATH, "//div[@class='card-body d-flex flex-column justify-content-between']")

    """ All Locator related to Total Devices Widget"""
    network_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']/main[@class='main']"
                                "/div/infrastructure/div[@class='row mx-0']/div[@class='pr-0 col-4']"
                                "/div[@class='card round-edge equalize-card mb-0']/div[@class='card-body"
                                " d-flex flex-column p-2']/div[@class='row mt-2']/div[1]/div[1]/div[1]")
    compute_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']/main[@class='main']"
                                "/div/infrastructure/div[@class='row mx-0']/div[@class='pr-0 col-4']"
                                "/div[@class='card round-edge equalize-card mb-0']/div[@class='card-body"
                                " d-flex flex-column p-2']/div[@class='row mt-2']/div[2]/div[1]/div[1]")
    storage_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']/main[@class='main']/div/"
                                "infrastructure/div[@class='row mx-0']/div[@class='pr-0 col-4']/div"
                                "[@class='card round-edge equalize-card mb-0']/div[@class='card-body "
                                "d-flex flex-column p-2']/div[@class='row mt-2']/div[3]/div[1]/div[1]")
    data_base_widget = (By.XPATH, "//body/app-root/app-main/div[@class='app-body']/main[@class='main']"
                                  "/div/infrastructure/div[@class='row mx-0']/div[@class='pr-0 col-4']"
                                  "/div[@class='card round-edge equalize-card mb-0']/div[@class='card-body d-flex"
                                  " flex-column p-2']/div[@class='row mt-2']/div[4]/div[1]")
    other_widget = (By.XPATH, "//div[@class='col-6 my-1 offset-3']//div[@class='card-body d-flex flex-column p-2']")
    network_tab = (By.CSS_SELECTOR, "span.font-lg.text-primary.font-500")

    total_devices_status = (By.XPATH, "//div[@class='col pr-1']//div[@class='card-body d-flex flex-column p-2']")
    firewall_lb_switches = (By.XPATH, "//div[@class='col pl-1']//div[@class='d-flex justify-content-around']")
    status_by_group = (By.XPATH, "//div[@class='card-body p-0 pt-2']")
    cisco_manuf = (By.XPATH, "//div[@class='card-body p-0 pt-2']//div[1]//div[1]")
    ws_model = (By.XPATH, "//button[normalize-space()='WS-C2950T-24']")
    events_by_severity = (By.XPATH, "//div[@class='col-8 d-flex justify-content-center align-items-center']")
    total_events = (By.CSS_SELECTOR, "body > app-root:nth-child(1) > app-main:nth-child(2) > div:nth-child(2) >"
                                     " main:nth-child(8) > div:nth-child(2) > infrastructure-network-"
                                     "devices:nth-child(2) >"" div:nth-child(3) > div:nth-child(2) > "
                                     "div:nth-child(1) > div:nth-child(3) > div:nth-child(1) > div:nth-child(2) >"
                                     " div:nth-child(1) > div:nth-child(1)")
    top_10_cpu_utilisation = (By.XPATH, "//div[@class='col pr-1']//div[@class='d-flex py-5 justify-content-center align-items-center'][normalize-space()='No data available.']")
    top_10_memory_utilisation = (By.XPATH, "//span[normalize-space()='Top 10 CPU Utilization']")
    alerts_details = (By.XPATH, "body > app-root:nth-child(1) > app-main:nth-child(2) > div:nth-child(2) > "
                                "main:nth-child(8) > div:nth-child(2) > infrastructure-network-"
                                "devices:nth-child(2) > div:nth-child(5) > div:nth-child(1) > "
                                "div:nth-child(1) > div:nth-child(3) > table:nth-child(1) > "
                                "tbody:nth-child(2) > tr:nth-child(1) > td:nth-child(1) > button:nth-child(1)")




    def verify_data_centre_widget(self):
        return self.find(*self.data_centre_widget)

    def verify_cabinet_widget(self):
        return self.find(*self.cabinet_widget)

    def verify_alerts_widget(self):
        return self.find(*self.alerts_widget)

    def verify_total_resources_widget(self):
        return self.find(*self.total_resources)

    def verify_total_devices_widget(self):
        return self.find(*self.total_devices)

    def verify_private_cloud_widget(self):
        return self.find(*self.private_cloud_widget)

    def verify_public_cloud_widget(self):
        return self.find(*self.public_cloud_widget)

    def verify_infrastructure_device_status_widget(self):
        return self.find(*self.infrastructure_device_status)

    def verify_top_alerts_widget(self):
        return self.find(*self.top_10_alerts)

    def verify_total_cost_widget(self):
        return self.find(*self.total_cost_widget)

    def verify_data_centre_cost_widget(self):
        return self.find(*self.data_centre_cost_widget)

    def verify_cloud_cost_widget(self):
        return self.find(*self.cloud_cost_widget)

    def verify_trailing_twelve_month_dc(self):
        return self.find(*self.trailing_twelve_months_dc)

    def verify_trailing_twelve_month_public_cloud(self):
        return self.find(*self.trailing_twelve_months_public_cloud)

    def verify_alerts_trends_widget(self):
        return self.find(*self.alerts_trend_widget)

    def verify_alerts_dc_cloud_devices_widgets(self):
        return self.find(*self.alerts_by_dc_clouds_devices_widgets)

    def verify_raw_events_widgets(self):
        return self.find(*self.raw_events_widget)

    def verify_network_widget(self):
        return self.find(*self.network_widget)

    def verify_compute_widget(self):
        return self.find(*self.compute_widget)

    def verify_storage_widget(self):
        return self.find(*self.storage_widget)

    def verify_data_base_widget(self):
        return self.find(*self.data_base_widget)

    def verify_other_widget(self):
        return self.find(*self.other_widget)

    def click_network_tab(self):
        self.click(self.network_tab)

    def verify_total_devices_status_widget(self):
        return self.find(*self.total_devices_status)

    def verify_firewalls_lb_switches(self):
        return self.find(*self.firewall_lb_switches)

    def verify_status_by_group_widget(self):
        return self.find(*self.status_by_group)

    def verify_cisco_manufacturer(self):
        return self.find(*self.cisco_manuf)

    def click_cisco_manuf(self):
        self.click(self.cisco_manuf)

    def click_ws_model(self):
        self.click(self.ws_model)

    def verify_ws_model(self):
        return self.find(*self.ws_model)

    def verify_events_by_severity(self):
        return self.find(*self.events_by_severity)

    def verify_total_events(self):
        return self.find(*self.total_events)

    def verify_top_10_cpu_utilisation(self):
        return self.find(*self.top_10_cpu_utilisation)

    def verify_top_10_memory_utilisation(self):
        return self.find(*self.top_10_memory_utilisation)

    def verify_alerts_details_widget(self):
        return self.find(*self.alerts_details)






    

