from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class HomePage(BasePage):
    account = (By.XPATH, "//img[@class='img-avatar']")
    logout = (By.XPATH, "//a[normalize-space()='Logout']")
    unityview = (By.XPATH, "//a[normalize-space()='UnityView']")
    monitoring = (By.XPATH, "//a[@class='nav-link'][normalize-space()='Monitoring']")
    unitycloud = (By.XPATH, "//a[contains(text(), 'UnityCloud')]")
    datacentre = (By.XPATH, "//a[@href='#/unitycloud/datacenter']")
    devices = (By.XPATH, "//span[normalize-space()='Devices']")
    private_cloud = (By.XPATH, "//a[@href='#/unitycloud/pccloud']")
    unity_setup = (By.XPATH, "//a[normalize-space()='UnitySetup']")
    public_cloud_page = (By.XPATH, "//span[normalize-space()='Integration']")
    unity_view = (By.XPATH, "//a[normalize-space()='UnityView']")
    public_cloud = (By.XPATH, "//a[@href='#/unitycloud/publiccloud']")
    infrastructure = (By.XPATH, "//a[@module='Datacenter,Private Cloud,Public Cloud']")
    services = (By.XPATH, "//a[@module='Services']")
    unity_connect = (By.XPATH, "//a[@module='UnityConnect']")
    support = (By.XPATH, "//a[normalize-space()='Support']")
    maintenance = (By.XPATH, "//a[@module='Maintenance']")
    integration_page = (By.XPATH, "//a[@module='Integrations']")

    def __init__(self, driver):
        super().__init__(driver)

    def click_logout_option(self):
        self.click(self.account)
        self.click(self.logout)

    def click_unityview_option(self):
        self.click(self.unityview)

    def click_monitoring_option(self):
        self.click(self.monitoring)

    def click_unitycloud_option(self):
        self.click(self.unitycloud)

    def click_datacentre_option(self):
        self.click(self.datacentre)

    def click_devices_option(self):
        self.click(self.devices)

    def click_private_cloud_page(self):
        self.click(self.private_cloud)

    def click_unity_view(self):
        self.click(self.unity_view)

    def click_unity_setup(self):
        self.click(self.unity_setup)

    def click_integration_page(self):
        self.click(self.integration_page)

    def click_public_cloud_module(self):
        self.click(self.public_cloud)

    def click_infrastructure_page(self):
        self.click(self.infrastructure)

    def click_services_module(self):
        self.click(self.services)

    def click_unity_connect(self):
        self.click(self.unity_connect)

    def click_support_module(self):
        self.click(self.support)

    def click_maintenance(self):
        self.click(self.maintenance)






