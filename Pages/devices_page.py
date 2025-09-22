from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class DevicesPage(BasePage):
    switches = (By.XPATH, "(//a[text()='Switches'])[2]")
    add_switch_button = (By.CSS_SELECTOR, ".font-xs-sm.mx-1")
    name = (By.XPATH, "//input[@id='name']")
    management_ip = (By.XPATH, "//input[@id='management_ip']")
    manufacturer = (By.XPATH, "//select[@id='manufacturer']")
    model = (By.CSS_SELECTOR, "#modelid")
    datacenter = (By.CSS_SELECTOR, "#dcId")
    size = (By.XPATH, "//input[@id='size']")
    collector = (By.CSS_SELECTOR, "#collectoruuid")
    submit_button = (By.XPATH, "//button[normalize-space()='Submit']")
    alert_msg = (By.XPATH, "//div[@role='alert']")
    search_devices = (By.XPATH, "//input[@id='prependedInput']")
    horizontal_dots_menu = (By.XPATH, "(//button[@id='button-container'])[2]")
    edit_button = (By.XPATH, "//button[@class='action-icons mt-1 mb-1 fas fa-pencil-alt font-sm']")
    asset_tag = (By.XPATH, "//input[@id='asset_tag']")
    support_ticket_icon = (By.XPATH, "//tbody/tr[1]/td[8]/button[3]")
    description = (By.XPATH, "//textarea[@id='description']")
    create_ticket_button = (By.XPATH, "//button[normalize-space()='Create Ticket']")
    alert_notification_icon = (By.XPATH, "//button[@class='action-icons mt-2 mb-1 fas fa-bell font-sm']")
    username_email = (By.XPATH, "//input[@id='input']")
    created_device = (By.XPATH, "//button[contains(normalize-space(), 'PK_11')]")
    edit_icon = (By.XPATH, "//form[1]//div[1]//div[1]//div[2]//button[1]")
    serial_number = (By.XPATH, "//input[@id='serial_number']")
    update_button = (By.XPATH, "//button[normalize-space()='Update']")
    switch_list = (By.XPATH, "//span[normalize-space()='Switch List']")
    delete_icon = (By.XPATH, "//button[@class='action-icons mt-1 mb-2 far fa-trash-alt font-sm']")
    yes_option = (By.XPATH, "//button[normalize-space()='Yes']")

    firewalls = (By.XPATH, "//a[text()='Firewalls']")
    add_firewall_button = (By.XPATH, "//span[@class='font-xs-sm mx-1']")
    firewall_list = (By.XPATH, "//span[normalize-space()='Firewall List']")


    def __init__(self, driver):
        super().__init__(driver)

    def click_switches_page_option(self):
        self.click(self.switches)

    def click_add_switch_button(self):
        self.click(self.add_switch_button)

    def enter_name(self, name):
        self.set(self.name, name)

    def enter_management_ip(self, management_ip):
        self.set(self.management_ip, management_ip)

    def click_manufacturer(self):
        self.click(self.manufacturer)

    def click_model(self):
        self.click(self.model)

    def click_datacenter(self):
        self.click(self.datacenter)

    def enter_size(self, size):
        self.set(self.size, size)

    def click_collector(self):
        self.click(self.collector)

    def click_submit_button(self):
        self.click(self.submit_button)

    def verify_alert_msg(self):
        return self.find(*self.alert_msg)

    def enter_search_devices(self, switch_name):
        self.set(self.search_devices, switch_name)

    def click_horizontal_dots_menu(self):
        self.click(self.horizontal_dots_menu)

    def get_horizontal_dots_menu(self):
        return self.find(*self.horizontal_dots_menu)

    def click_edit_button(self):
        self.click(self.edit_button)

    def enter_asset_tag(self, asset_tag):
        self.set(self.asset_tag, asset_tag)

    def enter_description(self, description):
        self.set(self.description, description)

    def click_support_ticket_icon(self):
        self.click(self.support_ticket_icon)

    def click_create_ticket_button(self):
        self.click(self.create_ticket_button)

    def get_create_ticket_button(self):
        return self.find(*self.create_ticket_button)

    def click_alert_notification_icon(self):
        self.click(self.alert_notification_icon)

    def enter_username_email(self, username_email):
        self.set(self.username_email, username_email)

    def click_on_created_device(self):
        self.click(self.created_device)

    def click_edit_icon(self):
        self.click(self.edit_icon)

    def enter_serial_number(self, serial_number):
        self.set(self.serial_number, serial_number)

    def click_update_button(self):
        self.click(self.update_button)

    def click_switch_list(self):
        self.click(self.switch_list)

    def get_switch_list(self):
        return self.find(*self.switch_list)

    def click_delete_icon(self):
        self.click(self.delete_icon)

    def click_yes_option(self):
        self.click(self.yes_option)

    def click_firewalls_page_option(self):
        self.click(self.firewalls)

    def verify_add_firewall_button(self):
        return self.find(*self.add_firewall_button)

    def click_add_firewall_button(self):
        self.click(self.add_firewall_button)

    def click_firewall_list(self):
        self.click(self.firewall_list)

    def get_firewall_list(self):
        return self.find(*self.firewall_list)



