import time

from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import datetime
# Get Current date
current_datetime = datetime.datetime.now()
# Format date into Desired String format
formatted_date = current_datetime.strftime("%d%m%y%H%M%S")


""" All the Private Cloud Locator and Function are below """


class PrivateCloudPage(BasePage):
    data_centre_list_name = (By.XPATH, "//*[contains(text(),'AutomationDatacentre')]")
    private_cloud_page = (By.XPATH, "//a[contains(text(),'Private Cloud')]")
    no_private_cloud = (By.XPATH, "//div[@class='empty-clouds text-center py-3']")
    add_click_here_private_cloud = (By.XPATH, "//span[@class='btn-link pointer-link']")
    add_private_cloud_menu_icon = (By.XPATH, "//a[@class='nav-link p-0']//i[@class='fa fa-ellipsis-v align-middle']")
    add_private_cloud_menu_icon_2 = (By.XPATH, "//a[i[contains(@class, 'fa-ellipsis-v')]]")
    add_private_cloud_from_menu = (By.XPATH, "//a[normalize-space()='Add']")
    select_cloud_type = (By.XPATH, "//select[@id='platform_type']")
    submit_button = (By.XPATH, "//button[normalize-space()='Submit']")
    private_cloud_vmware_list = (By.XPATH, "//*[contains(text(),'VmwareVcentre')]")
    vmware_vcentre = (By.XPATH, "//*[contains(text(),'VMware vCenter')]")
    private_cloud_vcloud_list = (By.XPATH, "//*[contains(text(),'Vcloud')]")
    vcentre_cloud = (By.XPATH, "//p[normalize-space()='VMware vCloud']")
    scroll_up_page = (By.TAG_NAME, 'body')
    more_cloud = (By.XPATH, "(//a[@class='nav-link rounded-top border-0'])[2]")

    scroll_down_page = (By.XPATH, "//modal-container[@role='dialog']")
    esxi_private_cloud = (By.XPATH, "//*[contains(text(),'ESXI')]")
    esxi = (By.XPATH, "//p[normalize-space()='ESXI']")

    custom_private_cloud = (By.XPATH, "//*[contains(text(),'Custom')]")
    custom = (By.XPATH, "//p[normalize-space()='Custom']")
    united_private_vcloud = (By.XPATH, "//*[contains(text(),'United Private Vcloud Vcentre')]")
    # VMWare Private cloud Locator
    cloud_name = (By.XPATH, "//input[@id='cloudname']")
    discover_resources = (By.XPATH, "//label[normalize-space()='Discover Resources']")
    manage_account = (By.XPATH, "//label[normalize-space()='Manage Account']")
    datacentre_name = (By.XPATH, "//select[@id='colocation_cloud']")
    hostname = (By.XPATH, "//input[@id='hostname']")
    user_name = (By.XPATH, "//input[@id='username']")
    password = (By.XPATH, "//input[@id='password']")
    resource_pool_name = (By.XPATH, "//input[@id='resource_pool_name']")
    select_collector = (By.XPATH, "//select[@id='collectoruuid']")
    all_devices_page = (By.XPATH, "//a[normalize-space()='All Devices']")
    virtual_machine_text = (By.XPATH, "//h4[normalize-space()='Virtual Machines']")
    virtual_machine = (By.XPATH, "//h4[normalize-space()='Virtual Machines']")
    vms_page = (By.XPATH, "//a[normalize-space()='Virtual Machines']")
    container_page = (By.XPATH, "//a[normalize-space()='Virtual Machines']")
    check_container_text = (By.XPATH, "//span[@class='ml-1 font-lg']")
    s3_page = (By.XPATH, "//a[normalize-space()='S3']")
    check_s3_text = (By.XPATH, "//span[@class='ml-1 font-lg']")
    data_base_page = (By.XPATH, "//a[normalize-space()='Databases']")
    refresh_button = (By.XPATH, "//button[@class='btn btn-pill btn-warning pull-right btn-sm ml-2']")
    null_data = (By.XPATH, "//div[@class='my-4 text-center']")
    check_vm_text_in_vm_page = (By.XPATH, "//span[@class='ml-1 font-lg']")
    check_database_text = (By.XPATH, "//span[@class='ml-1 font-lg']")

    #Create A Virtual Machine
    create_virtual_machine_button = (By.XPATH, "//span[normalize-space()='VM']")
    virtual_machine_dropdown = (By.XPATH, "//select[@class='form-control ng-untouched ng-pristine ng-valid']")
    vm_name = (By.XPATH, "//input[@id='name']")
    select_location = (By.XPATH, "//span[contains(text(),'10.128.7.21')]")
    select_global = (By.XPATH, "//span[contains(text(),'GLOBAL-SF10-LAB')]")
    select_back_button = (By.XPATH, "//button[normalize-space()='Back']")
    next_button = (By.XPATH, "//button[normalize-space()='Next']")
    save_and_run = (By.XPATH, "//button[normalize-space()='Save & Run']")
    linux_cluster = (By.XPATH, "//span[contains(text(),'Linux Cluster')]")
    system_vdc = (By.XPATH, "//span[contains(text(),'System vDC (df441656-d19f-4016-8884-65bef1327bf7)')]")
    storage_and_hard_disk = (By.XPATH, "//div[normalize-space()='lab-esx2']")
    select_windows = (By.XPATH, "//div[@class='form-group col-4']//select[@class='form-control ng-untouched ng-pristine ng-valid']")
    select_os_version = (By.XPATH, "//select[@class='form-control ng-untouched ng-pristine ng-valid']")
    select_new_network = (By.XPATH, "//select[contains(@class, 'form-control') and contains(@class, 'select-md')]")
    sumit_button = (By.XPATH, "//button[normalize-space()='Submit']")

    # Vcloud Private cloud locator
    organisation = (By.XPATH, "//input[@id='vcloud_org']")

    # OpenStack Private Cloud Locator
    project = (By.XPATH, "//input[@id='project']")
    domain_usable = (By.XPATH, "//input[@id='user_domain']")
    project_domain = (By.XPATH, "//input[@id='project_domain']")

    # Proxmox Private CLoud Locator
    host_address = (By.XPATH, "//input[@id='host_address']")

    # UnitedPrivateCloud KVM Locator
    domain = (By.XPATH, "//input[@id='host_address']")
    message_alert = (By.XPATH, "//div[@role='alert']")

    add_custom_button = (By.XPATH, "//span[@class='font-sm']")
    custom_management_ip = (By.XPATH, "//input[@id='management_ip']")
    custom_os = (By.XPATH, "//select[@id='osid']")
    add_tags_button = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-tag font-sm ml-1']")
    enter_new_tags = (By.XPATH, "//input[@placeholder='Enter a new tag']")

    more_icon = (By.XPATH, "//button[@id='button-container']")
    edit_icon = (By.XPATH, "//button[@class='action-icons mt-1 mb-1 fas fa-pencil-alt font-sm']")
    delete_icon = (By.XPATH, "//button[@class='action-icons mt-1 mb-2 far fa-trash-alt font-sm']")
    cancel_delete = (By.XPATH, "//button[normalize-space()='No']")
    confirm_delete = (By.XPATH, "//button[normalize-space()='Yes']")
    cancel_update = (By.XPATH, "//button[normalize-space()='Cancel']")
    close_success_message = (By.XPATH, "//button[@aria-label='Close']")
    # Update Custom Cloud
    edit_custom_cloud = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-pencil-alt font-sm ml-1']")

    delete_button = (By.XPATH, "//button[@class='action-icons mb-0 far fa-trash-alt font-sm ml-1']")

    error_message = (By.XPATH, "//div[@class= 'alert alert-danger alert-dismissible']")
    success_message = (By.XPATH, "//div[@role='alert' and contains(@class, 'alert-success')]")

    search_keyword = (By.XPATH, "//input[@id='prependedInput']")

    def verify_success_pop_up_message(self):
        return self.find(*self.message_alert)

    def click_private_cloud_page(self):
        self.click(self.private_cloud_page)

    def verify_private_cloud_exists(self):
        return self.find(*self.no_private_cloud)

    def click_add_private_cloud(self):
        self.click(self.add_click_here_private_cloud)

    def click_add_private_cloud_icon(self):
        self.click(self.add_private_cloud_menu_icon)

    def click_save_and_run(self):
        self.click(self.save_and_run)

    def click_add_private_cloud_menu_icon_second(self):
        self.click(self.add_private_cloud_menu_icon_2)

    def click_discover_resources_checkbox(self):
        self.click(self.discover_resources)

    def click_manage_account(self):
        self.click(self.manage_account)

    def click_add_private_cloud_from_menu(self):
        self.click(self.add_private_cloud_from_menu)

    def click_cloud_type_dropdown(self):
        self.click(self.select_cloud_type)

    def click_cloud_name(self):
        self.click(self.cloud_name)

    def enter_cloud_name(self, cloud_name):
        self.set(self.cloud_name, cloud_name)

    def click_datacentre(self):
        self.click(self.datacentre_name)

    def click_host_name(self):
        self.click(self.hostname)

    def enter_host_name(self, hostname):
        self.set(self.hostname, hostname)

    def click_username(self):
        self.click(self.user_name)

    def enter_username(self, user_name):
        self.set(self.user_name, user_name)

    def click_password(self):
        self.click(self.password)

    def enter_password(self, password):
        self.set(self.password, password)

    def click_resource_name(self):
        self.click(self.resource_pool_name)

    def enter_resource_pool_name(self, resource_pool_name):
        self.set(self.resource_pool_name, resource_pool_name)

    def select_collector_from_dropdown(self):
        self.click(self.select_collector)

    def click_submit_button(self):
        self.click(self.submit_button)

    def verify_vmware_private_cloud_list(self):
        return self.find(*self.private_cloud_vmware_list)

    def click_created_vmware_private_cloud(self):
        self.click(self.private_cloud_vmware_list)

    def verify_vmware_vcentre(self):
        return self.find(*self.vmware_vcentre)

    def verify_vcentre_private_cloud_list(self):
        return self.find(*self.private_cloud_vcloud_list)

    def click_created_vcentre_cloud(self):
        self.click(self.private_cloud_vcloud_list)

    def verify_vcentre_private_cloud(self):
        return self.find(*self.vcentre_cloud)


    def click_organisation_name(self):
        self.click(self.organisation)

    def enter_organisation_name(self, organisation):
        self.set(self.organisation, organisation)

    def make_scroll_up_page(self):
        self.find(*self.scroll_up_page)
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

    def make_scroll_down_page(self):
        modal_element = self.find(*self.scroll_down_page)  # Adjust this to your modal's selector
        self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", modal_element)
        time.sleep(2)

    def verify_created_esxi_cloud(self):
        return self.find(*self.esxi_private_cloud)

    def click_on_created_esxi_cloud(self):
        self.click(self.esxi_private_cloud)

    def verify_esxi_cloud(self):
        return self.find(*self.esxi)

    def verify_created_custom_cloud(self):
        return self.find(*self.custom_private_cloud)

    def click_on_created_custom_cloud(self):
        self.click(self.custom_private_cloud)

    def verify_custom_cloud(self):
        return self.find(*self.custom)

    def click_all_devices_page(self):
        self.click(self.all_devices_page)

    def verify_vms_data(self):
        return self.find(*self.virtual_machine)

    def click_virtual_machine_page(self):
        self.click(self.vms_page)

    def verify_vm_text_in_vm_page(self):
        return self.find(*self.check_vm_text_in_vm_page)

    def click_container_page(self):
        self.click(self.container_page)

    def verify_container_text(self):
        return self.find(*self.check_container_text)

    def click_s3_page(self):
        self.click(self.s3_page)

    def verify_s3_page(self):
        return self.find(*self.check_s3_text)

    def click_database_page(self):
        self.click(self.data_base_page)

    def verify_database_page(self):
        return self.find(*self.check_database_text)

    def click_created_united_private_vcloud(self):
        self.click(self.united_private_vcloud)

    def verify_united_private_cloud(self):
        self.find(*self.united_private_vcloud)

    def click_add_vm_button(self):
        self.click(self.create_virtual_machine_button)

    def select_vm_type_dropdown(self):
        self.click(self.virtual_machine_dropdown)

    def click_on_next_button(self):
        self.click(self.next_button)

    def click_vm_name(self):
        self.click(self.vm_name)

    def enter_vm_name(self, vm_name):
        self.set(self.vm_name, vm_name)

    def select_vm_location(self):
        self.click(self.select_location)

    def click_global_vm(self):
        self.click(self.select_global)

    def click_linux_cluster(self):
        self.click(self.linux_cluster)

    def select_storage_and_hard_disk(self):
        self.click(self.storage_and_hard_disk)

    def select_windows_dropdown(self):
        self.click(self.select_windows)

    def select_os_version_dropdown(self):
        self.click(self.select_os_version)

    def select_new_network_dropdown(self):
        self.click(self.select_new_network)

    def click_on_submit_button(self):
        self.click(self.submit_button)

    def click_system_vdc(self):
        self.click(self.system_vdc)

    def click_add_custom_button(self):
        self.click(self.add_custom_button)

    def click_management_ip(self):
        self.click(self.custom_management_ip)

    def enter_management_ip(self, custom_management_ip):
        self.set(self.custom_management_ip, custom_management_ip)

    def select_custom_os_dropdown(self):
        self.click(self.custom_os)

    def click_update_tags_button(self):
        self.click(self.add_tags_button)

    def click_enter_new_tags(self):
        self.click(self.enter_new_tags)

    def enter_new_tags_vm(self, enter_new_tags):
        self.set(self.enter_new_tags, enter_new_tags)

    def click_more_icon(self):
        self.click(self.more_icon)

    def click_edit_icon(self):
        self.click(self.edit_icon)

    def click_delete_button(self):
        self.click(self.delete_icon)

    def click_cancel_delete(self):
        self.click(self.cancel_delete)

    def click_confirm_delete(self):
        self.click(self.confirm_delete)

    def click_update_custom_cloud_name(self):
        self.click(self.cloud_name)

    def enter_update_cloud_name(self, cloud_name):
        self.set(self.cloud_name, cloud_name)

    def click_update_custom_cloud_button(self):
        self.click(self.edit_custom_cloud)

    def delete_cloud_button(self):
        self.click(self.delete_button)

    def verify_error_message(self):
        return self.find(*self.error_message)

    def verify_success_message(self):
        return self.find(*self.success_message)

    def click_cancel_update_vmware(self):
        self.click(self.cancel_update)

    def click_more_cloud_option(self):
        self.click(self.more_cloud)

    def click_esxi_on_cloud_page(self):
        self.click(self.esxi)

    def click_data_list_name(self):
        self.click(self.data_centre_list_name)

    def click_close_success_message(self):
        self.click(self.close_success_message)

    def click_search_keyword(self):
        self.click(self.search_keyword)

    def enter_search_keyword(self, search_keyword):
        self.set(self.search_keyword, search_keyword)















