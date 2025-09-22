import time

from selenium.common import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class MonitoringPage(BasePage):
    noc_view_page_option = (By.XPATH, "//a[@class='nav-link tabs-level1-link border-0'][normalize-space()='']")
    device_status = (By.XPATH, "//small[normalize-space()='Status']")
    device_errors = (By.XPATH, "//small[normalize-space()='Errors']")
    edit_button = (By.CSS_SELECTOR, ".fa.fa-lg.text-success.fa-edit")
    watch_icon = (By.XPATH, "//span[@class='fa fa-lg text-success fa-eye']")
    add_group = (By.XPATH, "//button[normalize-space()='Add Group']")
    group_name = (By.XPATH, "//input[@id='name']")
    group_description = (By.XPATH, "//input[@id='desc']")
    submit_button = (By.XPATH, "//button[normalize-space()='Submit']")
    created_group_name = (By.XPATH, "//span[@class='text-warning h6']")

    add_device_icon = (By.XPATH, "//i[@class='fa fa-plus position-absolute align-middle']")
    device_category_dropdown = (By.XPATH, "//select[@id='deviceCategory']")
    device_list_dropdown = (By.XPATH, "//button[@class='dropdown-toggle truncate btn btn-default btn-block']")
    device_list_option = (By.XPATH, "//li[4]//a[1]//span[2]")
    device_list_menu = (By.XPATH, "//ul[@class='dropdown-menu']")
    card_body = (By.XPATH, "//div[@class='card-body']//div[2]")
    add_device_button = (By.XPATH, "//button[normalize-space()='Add']")

    edit_icon = (By.XPATH, "//div[@id='cdk-drop-list-0']//div[1]//device-group[1]//div[1]//div[1]//div[1]//button[1]")
    validation_message = (By.XPATH, "//div[@class='invalid-feedback']")
    delete_group_icon = (By.XPATH, "//div[@id='cdk-drop-list-0']//div[1]//device-group[1]//div[1]//div[1]//div[1]//button[2]")
    delete_yes_button = (By.XPATH, "//button[normalize-space()='Yes']")
    delete_no_button = (By.XPATH, "//button[normalize-space()='No']")
    delete_device_icon = (By.XPATH, "//i[@class='icon-close font-weight-bolder']")

    error_count = (By.XPATH, "//small[@class='text-sm']")
    refresh_button = (By.XPATH, "//i[@class='fas fa-sync']")

    system_page_option = (By.XPATH, "//a[text()='System']")
    add_widget_button = (By.XPATH, "//button[normalize-space()='Add Widget']")
    click_here_link_to_add_widget = (By.XPATH, "//span[@class='btn-link pointer-link']")
    device_type = (By.XPATH, "//select[@id='device_type']")
    device_name = (By.XPATH, "//select[@id='device']")
    graph = (By.XPATH, "//button[normalize-space()='Select']")
    enter_graph = (By.XPATH, "//input[@placeholder='Search...']")
    graph_option = (By.CSS_SELECTOR, "li:nth-child(4) a:nth-child(1) span:nth-child(2)")
    widget_card_body = (By.XPATH, "//div[@class='card-body']")
    edit_widget_button = (By.XPATH, "//button[@class='action-icons ml-1 fas fa-pencil-alt font-sm pull-right']")
    delete_button = (By.XPATH, "//button[@class='action-icons ml-1 far fa-trash-alt font-sm pull-right']")
    card_header = (By.XPATH, "//div[@class='card-header']")

    filter_widget_option = (By.XPATH, "//select[@class='form-control w-100 ng-valid ng-pristine ng-touched']")
    update_button = (By.XPATH, "//button[normalize-space()='Update']")

    configuration_page_option = (By.XPATH, "//main[@class='main']//li[3]//a[1]")
    all_devices = (By.XPATH, "//div[@class='text-medium-emphasis font-weight-bold text-primary small']")
    actions = (By.XPATH, "//th[normalize-space()='Actions']")
    edit_device_configuration = (By.XPATH, "//tbody/tr[1]/td[15]/button[2]")
    snmp_string = (By.CSS_SELECTOR, "body > modal-container:nth-child(10) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > form:nth-child(1) > div:nth-child(2) > div:nth-child(4) > custom-password-field:nth-child(3) > div:nth-child(1) > input:nth-child(1)")
    save_button = (By.XPATH, "//button[normalize-space()='Save']")
    failed_configuration_msg = (By.XPATH, "//div[@class='col-8 text-danger']")
    not_configured_card = (By.XPATH, "//div[@class='card pointer-link border border-warning']//div[@class='card-body p-3 d-flex align-items-center']")
    device_checkbox_one = (By.XPATH, "(//i[@class='far fa-square'])[2]")
    device_checkbox_two = (By.XPATH, "(//i[@class='far fa-square'])[3]")
    edit_configuration_button = (By.XPATH, "//button[normalize-space()='Edit']")
    snmp_version = (By.XPATH, "//select[@id='snmp_version']")
    snmp_string_through_edit_button = (By.XPATH, "(//input[@id='undefined'])[1630]")
    filter_device_type = (By.CSS_SELECTOR, ".form-control.ng-pristine.ng-valid.ng-touched")
    filter_snmp_version = (By.XPATH, "//select[@class='form-control ng-valid ng-pristine ng-touched']")
    search_device = (By.XPATH, "//input[@id='prependedInput']")
    filter_button = (By.XPATH, "//button[normalize-space()='Filter']")
    device_type_menu = (By.XPATH, "//tbody/tr[15]/td[3]")

    def __init__(self, driver):
        super().__init__(driver)

    def verify_noc_view_page_option(self):
        return self.find(*self.noc_view_page_option)

    def verify_device_status(self):
        return self.find(*self.device_status)

    def verify_device_errors(self):
        return self.find(*self.device_errors)

    def click_edit_button(self):
        self.click(self.edit_button)

    def click_add_group(self):
        self.click(self.add_group)

    def click_group_name(self):
        self.click(self.group_name)

    def enter_group_name(self, group_name):
        self.set(self.group_name, group_name)

    def click_group_description(self):
        self.click(self.group_description)

    def enter_group_description(self, group_description):
        self.set(self.group_description, group_description)

    def click_submit_button(self):
        self.click(self.submit_button)

    def get_created_group_name(self):
        return self.find(*self.created_group_name)

    def click_add_device_icon(self):
        self.click(self.add_device_icon)

    def verify_add_device_icon(self):
        return self.find(*self.add_device_icon)

    def click_device_category_dropdown(self):
        self.click(self.device_category_dropdown)

    def click_device_list_dropdown(self):
        self.click(self.device_list_dropdown)

    def get_device_list_dropdown(self):
        return self.find(*self.device_list_dropdown)

    def click_device_list_option(self):
        self.click(self.device_list_option)
        self.click(self.card_body)

    def click_card_body(self):
        self.click(self.card_body)

    def get_device_list_option(self):
        return self.find(*self.device_list_option)

    def get_device_list_menu(self):
        return self.find_elements(*self.device_list_menu)

    def click_add_device_button(self):
        self.click(self.add_device_button)

    def click_edit_icon(self):
        self.click(self.edit_icon)

    def verify_validation_message(self):
        return self.find(*self.validation_message)

    def click_delete_icon(self):
        self.click(self.delete_group_icon)

    def click_delete_yes_button(self):
        self.click(self.delete_yes_button)

    def click_delete_no_button(self):
        self.click(self.delete_no_button)

    def click_delete_device_icon(self):
        self.click(self.delete_device_icon)

    def get_error_count(self):
        return self.find(*self.error_count)

    def click_device_errors(self):
        self.click(self.device_errors)

    def click_refresh_button(self):
        self.click(self.refresh_button)

    def click_system_page_option(self):
        self.click(self.system_page_option)

    def verify_system_page_option(self):
        return self.find(*self.system_page_option)

    def click_add_widget_button(self):
        self.click(self.add_widget_button)

    def click_click_here_link_to_add_widget(self):
        self.click(self.click_here_link_to_add_widget)

    def get_click_here_link_to_add_widget(self):
        return self.find(*self.click_here_link_to_add_widget)

    def click_device_type(self):
        self.click(self.device_type)

    def click_device_name(self):
        self.click(self.device_name)

    def click_graph(self):
        self.click(self.graph)

    def click_search_graph(self):
        self.click(self.enter_graph)

    def enter_graph_name(self, graph_name):
        self.set(self.enter_graph, graph_name)

    def select_graph_option(self):
        self.click(self.graph_option)

    def click_widget_card_body(self):
        self.click(self.widget_card_body)

    def verify_edit_widget_button(self):
        return self.find(*self.edit_widget_button)

    def click_delete_button(self):
        self.click(self.delete_button)

    def click_card_header(self):
        self.click(self.card_header)

    def verify_click_here_link(self):
        return self.find(*self.click_here_link_to_add_widget)

    def click_filter_widget_option(self):
        self.click(self.filter_widget_option)

    def click_update_button(self):
        self.click(self.update_button)

    def click_configuration_page_option(self):
        self.click(self.configuration_page_option)

    def click_all_devices(self):
        self.click(self.all_devices)

    def verify_actions_from_menu(self):
        return self.find(*self.actions)

    def click_edit_device_configuration(self):
        self.click(self.edit_device_configuration)

    def enter_SNMP_string(self, snmp_string):
        self.set(self.snmp_string, snmp_string)

    def click_save_button(self):
        self.click(self.save_button)

    def verify_failed_configuration_msg(self):
        return self.find(*self.failed_configuration_msg)

    def verify_not_configured_card(self):
        return self.find(*self.not_configured_card)

    def click_device_checkbox_one(self):
        self.click(self.device_checkbox_one)

    def click_device_checkbox_two(self):
        self.click(self.device_checkbox_two)

    def click_edit_configuration_button(self):
        self.click(self.edit_configuration_button)

    def click_snmp_version(self):
        self.click(self.snmp_version)

    def enter_SNMP_string_for_multiple_devices(self, snmp_string):
        self.set(self.snmp_string_through_edit_button, snmp_string)

    def click_filter_device_type(self):
        self.click(self.filter_device_type)

    def click_filter_snmp_version(self):
        self.click(self.filter_snmp_version)

    def enter_device_name_or_type_in_search(self, device_type):
        self.set(self.search_device, device_type)

    def click_filter_button(self):
        self.click(self.filter_button)

    def verify_device_type_from_menu(self):
        return self.find(*self.device_type_menu)