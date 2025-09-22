import logging
import time
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from Pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")
from selenium.common import InvalidElementStateException, ElementClickInterceptedException, NoSuchElementException
from selenium.webdriver.support.ui import Select


class MaintenancePage(BasePage):
    maintenance = (By.XPATH, "//button[@class='btn btn-warning mr-2']")
    name = (By.XPATH, "//input[@placeholder='Enter Name']")
    description = (By.XPATH, "//textarea[@placeholder='Enter Description']")
    infrastructure_type = (By.XPATH, "//select[@formcontrolname='infrastructure_type']")
    correlate = (By.XPATH, "//input[@formcontrolname='correlate_all_alerts']")
    user_and_group = (By.XPATH, "//button[@class='action-icons fas fa-plus']")
    p_kale = (By.XPATH, "//span[normalize-space()='pkale-unity@unitedlayer.com']")
    s_shaikh = (By.XPATH, "//span[normalize-space()='sshaikh@unitedlayer.com']")
    schedule_time = (By.XPATH, "//select[@formcontrolname='timezone']")
    start_date = (By.XPATH, "//input[@name='start_date']")
    hour = (By.XPATH, "//input[@formcontrolname='schedule_start_time_hr']")
    end_hour = (By.XPATH, "//input[@formcontrolname='schedule_end_time_hr']")
    end_minute = (By.XPATH, "//input[@formcontrolname='schedule_end_time_min']")
    minute = (By.XPATH, "//input[@formcontrolname='schedule_start_time_min']")
    end_date = (By.XPATH, "//input[@name='end_date']")
    submit = (By.XPATH, "//button[normalize-space()='Submit']")
    success_message = (By.XPATH, "//div[@role='alert']")
    enable_button = (By.XPATH, "//div[@class='col-2 pr-0']//label[@class='pointer-link active']")
    select_start_date = (By.XPATH, "//span[@class='owl-dt-calendar-cell-content owl-dt-calendar-cell-selected']")
    select_end_date = (By.XPATH, "//td[@aria-label='March 21, 2025']")
    next_month = (By.XPATH, "//button[@aria-label='Next month']//span[@class='owl-dt-control-content owl-dt-control"
                            "-button-content']//*[name()='svg']")
    edit_button = (By.XPATH, "//tbody/tr[1]/td[7]/button[1]")
    checkbox_before = (By.XPATH, "//input[@formcontrolname='send_before_window']")
    checkbox_after = (By.XPATH, "//input[@formcontrolname='send_after_window']")
    disable_button = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]/unity-support"
                                "-maintenance[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/table[1]/tbody"
                                "[1]/tr[1]/td[6]/div[1]/ul[1]/li[2]/label[1]/span[1]")
    enable_maintenance = (By.XPATH, "//tbody/tr[1]/td[6]/div[1]/ul[1]/li[1]/label[1]")
    select_status = (By.XPATH, "//select[@type='text']")
    search_keyword = (By.XPATH, "//input[@id='prependedInput']")
    list_data = (By.XPATH, "//div[normalize-space()='test_maintenance']")
    status_alerts = (By.XPATH, "//div[@role='alert']")
    delete_button = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]/unity-support-maintenance"
                               "[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/table[1]/tbody[1]/tr[1]/td[7]/button[2]")
    confirm_delete = (By.XPATH, "//button[normalize-space()='Delete']")

    def click_add_maintenance(self):
        self.click(self.maintenance)

    def click_name(self):
        self.click(self.name)

    def enter_name(self, name):
        self.set(self.name, name)

    def click_description(self):
        self.click(self.description)

    def enter_description(self, desc):
        self.set(self.description, desc)

    def click_infrastructure(self):
        self.click(self.infrastructure_type)

    def click_correlate(self):
        self.click(self.correlate)

    def click_user_group(self):
        self.click(self.user_and_group)

    def find_pooja_email(self):
        return self.find(*self.p_kale)

    def click_pooja(self):
        self.click(self.p_kale)

    def find_shaikh_email(self):
        return self.find(*self.s_shaikh)

    def click_shaikh(self):
        self.click(self.s_shaikh)

    def click_time_zone(self):
        time_zone = self.find(*self.schedule_time)
        time_zone.click()
        select = Select(time_zone)
        select.select_by_visible_text("Asia/Kolkata")

    def click_start_time(self):
        self.click(self.start_date)

    def enter_start_date(self, start):
        self.set(self.start_date, start)

    def click_hour(self):
        self.click(self.hour)

    def enter_hour(self, hour):
        self.set(self.hour, hour)

    def click_minute(self):
        self.click(self.minute)

    def enter_minute(self, minute):
        self.set(self.minute, minute)

    def click_end_date(self):
        self.click(self.end_date)

    def enter_end_date(self, end_date):
        self.set(self.end_date, end_date)

    def click_submit_button(self):
        self.click(self.submit)

    def verify_success_message(self):
        return self.find(*self.success_message)

    def click_enable_button(self):
        self.click(self.enable_button)

    def click_start_date(self):
        self.click(self.select_start_date)

    def click_end_date_calender(self):
        self.click(self.select_end_date)

    def click_next_month(self):
        self.click(self.next_month)

    def click_end_hour(self):
        self.click(self.end_hour)

    def enter_end_hour(self, hour):
        self.set(self.end_hour, hour)

    def enter_end_minute(self, minute):
        self.set(self.end_minute, minute)

    def click_end_minute(self):
        self.click(self.end_minute)

    def click_before_window(self):
        self.click(self.checkbox_before)

    def click_after_widow_end(self):
        self.click(self.checkbox_after)

    def click_enable_status(self):
        self.click(self.enable_maintenance)

    def click_disable_status(self):
        self.click(self.disable_button)

    def select_maintenance_status(self):
        self.click(self.select_status)

    def click_search_keyword(self):
        self.click(self.search_keyword)

    def enter_keyword(self, keyword):
        self.set(self.search_keyword, keyword)

    def click_edit_button(self):
        self.click(self.edit_button)

    def verify_maintenance_list_data(self):
        return self.find(*self.list_data)

    def verify_status_alerts(self):
        return self.find(*self.status_alerts)

    def click_delete_button(self):
        self.click(self.delete_button)

    def click_confirm_delete(self):
        self.click(self.confirm_delete)


