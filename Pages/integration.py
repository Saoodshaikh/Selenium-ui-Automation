import time
from selenium.webdriver import ActionChains, Keys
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
import pyautogui
from selenium.common import StaleElementReferenceException, ElementClickInterceptedException, NoSuchElementException

class IntegrationPage(BasePage):

    search_keyword = (By.XPATH, "//input[@id='prependedInput']")

    """ Private Cloud Locators"""
    integrate_button = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]"
                                  "/unity-setup-integration[1]/div[1]/div[1]/div[1]/div[1]/usi-"
                                  "pc-integration-widget[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/button[2]")
    vcloud_director_integration = (By.XPATH, "//div[@class='col']//div[2]//div[1]//div[1]//div[2]//div[2]//button[2]")
    private_cloud_exists = (By.XPATH, "//h5[normalize-space()='Private Cloud']")
    esxi_view_details_page = (By.XPATH, "(//button[@modulename='Private Cloud' and @accesstype='"
                                        "View Private Cloud'])[1]")
    cloud_controller_esxi = (By.XPATH, "//*[contains(text(),'ESXI')]")
    vcloud_director_view_details = (By.XPATH, "(//button)[25]")
    cloud_controller_vcloud_director = (By.XPATH, "//*[contains(text(),'Vcloud')]")
    vmware_vcentre_integration_button = (By.XPATH, "(//button[@modulename='Private Cloud'])[6]")
    vmware_vcentre_view_details = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]"
                                             "/unity-setup-integration[1]/div[1]/div[1]/div[1]/div[1]/"
                                             "usi-pc-integration-widget[1]/div[1]/div[6]/div[1]/div[1]/div"
                                             "[2]/div[2]/button[1]")
    cloud_controller_vmware = (By.XPATH, "//*[contains(text(),'VmwareVcentre')]")
    united_private_cloud_vcntre_integration = (By.XPATH, "(//button[@modulename='Private Cloud'])[8]")
    united_view_details = (By.XPATH, "(//button[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right ng-star-inserted'])[13]")
    united_private_cloud = (By.XPATH, "//*[contains(text(),'United Private Vcloud Vcentre')]")
    success_message = (By.XPATH, "//div[@role='alert' and contains(@class, 'alert-success')]")

    """ Public Cloud Locators """

    """ All Azure account Locator define below """
    azure_account_integration_button = (By.XPATH, "//usi-public-cloud//div[@class='row mb-4']"
                                                  "//div[1]//div[1]//div[1]//div[2]//div[2]//button[2]")
    azure_name = (By.XPATH, "//input[@id='name']")
    azure_client_id = (By.XPATH, "//input[@id='client_id']")
    azure_tenant_id = (By.XPATH, "//input[@id='tenant_id']")
    azure_secret_id = (By.XPATH, "//input[@id='client_secret']")
    azure_subscription_id = (By.XPATH, "//input[@id='subscription_id']")
    next_button = (By.XPATH, "//button[normalize-space()='Next']")
    azure_next_button = (By.XPATH, "//button[@type='button' and text()='Next']")
    resource_services = (By.XPATH, "//select[@id='discover_services']")
    manage_checkbox = (By.XPATH, "//label[normalize-space()='Manage']")
    azure_ad_integration = (By.XPATH, "//label[normalize-space()='Azure AD Attribute Mapping']")
    azure_ad_resource_type = (By.XPATH, "//select[@type='text']")
    azure_ad_unity_attribute = (By.XPATH, "//select[@formcontrolname='unity_attr']")
    azure_ad_entity = (By.XPATH, "//select[@formcontrolname='azure_attr']")
    add_azure_condition = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-plus font-sm ml-1 ng-star-inserted']")

    custom_services = (By.XPATH, "//button[normalize-space()='Select']")
    cancel_integration = (By.XPATH, "//button[normalize-space()='Cancel']")
    save_schedule_history = (By.XPATH, "//button[normalize-space()='Save & Run']")
    save_and_schedule_history = (By.XPATH, "//button[normalize-space()='Save & Run']")
    azure_view_details = (By.XPATH, "//usi-public-cloud//div[@class='row mb-4']"
                                    "//div[1]//div[1]//div[1]//div[2]//div[2]//button[1]")
    created_azure_cloud = (By.XPATH, "//*[contains(text(),'TestAzure')]")
    resources_page = (By.XPATH, "//div[normalize-space()='Virtual Networks']")

    """ All the locator of AWS account have below """
    aws_integration_button = (By.XPATH, "//usi-public-cloud//div[2]//div[1]//div[1]//div[2]//div[2]//button[2]")
    aws_account_name = (By.XPATH, "//input[@id='name']")
    aws_access_key = (By.XPATH, "//input[@id='access_key']")
    aws_secret_key = (By.XPATH, "//input[@id='secret_key']")

    aws_view_details_button = (By.XPATH,"//usi-public-cloud//div[2]//div[1]//div[1]//div[2]//div[2]//button[1]")
    aws_sync_now = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-sync font-sm ml-1']")
    schedule_history_button = (By.XPATH, "//tbody/tr[2]/td[4]/button[2]")
    schedule_history_pending = (By.XPATH, "//td[normalize-space()='PENDING']")
    schedule_history_success = (By.XPATH, "//td[normalize-space()='SUCCESS']")
    schedule_history_failure = (By.XPATH, "//body[1]/modal-container[1]/div[1]/div[1]/div[1]/div[2]"
                                          "/table[1]/tbody[1]/tr[1]/td[4]")
    close_schedule_history = (By.XPATH, "//button[normalize-space()='Close']")
    change_api_key = (By.XPATH, "//button[@class='action-icons mb-0 fa fa-key font-sm ml-1']")
    submit_button = (By.XPATH, "//button[normalize-space()='Submit']")
    more_option = (By.XPATH, "//button[@id='button-container']")
    delete_button = (By.XPATH, "//button[@tooltip='Delete Account']")
    cancel_delete_data = (By.XPATH, "//button[normalize-space()='No']")
    confirm_delete = (By.XPATH, "//button[normalize-space()='Yes']")
    edit_button = (By.XPATH, "//button[@tooltip='Edit Account']")
    actions = (By.XPATH, "//th[normalize-space()='Actions']")
    cancel_button = (By.XPATH, "//button[normalize-space()='Cancel']")
    refresh_page = (By.XPATH, "//i[@class='fas fa-sync']")
    back_button = (By.XPATH, "//i[@class='fa fa-arrow-left']")
    aws_image = (By.XPATH, "//div[@class='col-3']//img[@alt='AWS']")

    """ Google Cloud Locators defined below"""
    google_cloud_integration = (By.XPATH, "//usi-public-cloud-gcp-widget"
                                          "//button[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    google_account_name = (By.XPATH, "//input[@id='name']")
    google_account_email = (By.XPATH, "//input[@id='email']")
    service_account_info = (By.XPATH, "//textarea[@id='service_account_info']")
    select_region = (By.XPATH, "//select[@id='select3']")
    show_inventory = (By.XPATH, "//button[@class='action-icons mb-0 fa fa-list-ul font-sm ml-1']")
    check_vm_page = (By.XPATH, "//span[@class='ml-1 font-lg']")
    snap_shot_page = (By.XPATH, "//a[normalize-space()='Snapshots']")
    verify_snapshot_page = (By.XPATH, "//span[@class='ml-1 font-lg']")
    containers_page = (By.XPATH, "//a[normalize-space()='Containers']")
    verify_containers = (By.XPATH, "//span[@class='ml-1 font-lg']")
    gcp_back_button = (By.XPATH, "//a[@class='nav-link py-0 align-middle']")
    oci_view_details_button = (By.XPATH, "//usi-public-cloud-gcp-widget"
                                         "//button[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    add_billing_details = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-money-check-alt font-sm ml-1']")
    billing_account = (By.XPATH, "//select[@id='billing_account']")
    select_dataset = (By.XPATH, "//select[@id='dataset']")
    support_ticket_button = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-ticket-alt font-sm ml-1']")
    description = (By.XPATH, "//textarea[@id='description']")
    create_ticket_button = (By.XPATH, "//button[normalize-space()='Create Ticket']")
    edit_oci_cloud = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-pencil-alt font-sm ml-1']")

    """ All the Oracle cloud locator is defined below """
    integrate_oracle_cloud = (By.XPATH, "//usi-public-cloud-oracle-widget"
                                        "//button[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    oracle_account_name = (By.XPATH, "//input[@id='name']")
    oracle_user_id = (By.XPATH, "//input[@id='user_ocid']")
    oracle_tenancy_id = (By.XPATH, "//input[@id='tenancy_ocid']")
    oracle_region = (By.XPATH, "//button[normalize-space()='Select']")
    oracle_search_keyword = (By.XPATH, "//input[@placeholder='Search...']")
    san_josh_location = (By.XPATH, "//span[normalize-space()='US West (San Jose)']")
    oracle_fingerprint = (By.XPATH, "//input[@id='fingerprint']")
    oracle_private_key = (By.XPATH, "//input[@id='file-pem-input']")
    oci_view_details = (By.XPATH, "//usi-public-cloud-oracle-widget"
                                  "//button[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    created_oci_cloud = (By.XPATH, "//*[contains(text(),'OracleAccount')]")
    verify_resources = (By.XPATH, "//span[@class='ml-1']")
    back_button_oci_page = (By.XPATH, "//i[@class='fa fa-arrow-left']")
    sync_now = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-sync font-sm ml-1']")
    oci_schedule_history = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-history font-sm ml-1']")
    cancel_schedule_button = (By.XPATH, "//a[@class='card-header-action btn-close']")
    verify_cancel_history_page = (By.XPATH, "//th[normalize-space()='Discover Resources']")

    """ All the ITSM locator defined below """

    """ Service Now """
    integrate_service_now = (By.XPATH, "//usi-servicenow-widget//button"
                                       "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    service_now_name = (By.XPATH, "//input[@id='name']")
    instance_url = (By.XPATH, "//input[@id='instance_url']")
    username = (By.XPATH, "//input[@id='username']")
    password = (By.XPATH, "(//input[@id='password'])[1]")
    check_itsm = (By.XPATH, "//label[normalize-space()='ITSM']")
    check_cmdb = (By.XPATH, "//label[normalize-space()='CMDB']")
    allow_delete = (By.XPATH, "//label[normalize-space()='Allow Delete']")
    save_and_next = (By.XPATH, "//button[normalize-space()='Save & Next']")

    sync_devices = (By.XPATH, "//label[normalize-space()='Sync Existing Devices']")
    unity_one_device_type = (By.XPATH, "//select[@formcontrolname='unity_device']")
    service_now_resource_type = (By.XPATH, "//select[@class='form-control ng-untouched ng-pristine ng-invalid']")
    unity_attribute_mapping = (By.XPATH, "//select[@formcontrolname='unity_attr']")
    service_now_attribute_mapping = (By.XPATH, "//select[@formcontrolname='servicenow_attr']")
    save_button = (By.XPATH, "//button[normalize-space()='Save']")

    service_now_view_details = (By.XPATH, "//usi-servicenow-widget//button"
                                          "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")

    ticket_management_icon = (By.XPATH, "//button[@class='action-icons mb-0 fa fa-list-ul font-sm ml-1']")
    history_icon = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-history font-sm ml-1']")
    cancel_history = (By.XPATH, "//i[@class='fas fa-times']")
    service_edit_button = (By.XPATH, "//body[1]/app-root[1]/app-main"
                                     "[1]/div[1]/main[1]/div[1]/usi-servicenow[1]/div[1]/div[1]/div[1]/div"
                                     "[1]/div[1]/div[2]/table[1]/tbody[1]/tr[1]/td[9]/button[2]")

    """ Dynamic CRM """
    integrate_crm = (By.XPATH, "//usi-ms-dynamics-crm-widget"
                                  "//button[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    go_to_ticket_management = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]/usi-ms-dynamics-"
                                         "crm[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/table"
                                         "[1]/tbody[1]/tr[1]/td[6]/button[1]")
    verify_ticket = (By.XPATH, "//tbody/tr[1]/td[1]")
    crm_name = (By.XPATH, "//input[@id='name']")
    crm_url = (By.XPATH, "//input[@id='crm_url']")
    client_id = (By.XPATH, "//input[@id='client_id']")
    tenant_id = (By.XPATH, "//input[@id='tenant_id']")
    crm_account_id = (By.XPATH, "//input[@id='crm_account_uuid']")
    access_type = (By.XPATH, "//select[@id='access_type']")
    crm_username = (By.XPATH, "//input[@id='username']")
    crm_password = (By.XPATH, "//input[@id='password']")
    default_checkbox = (By.XPATH, "//input[@id='is_default']")
    created_crm = (By.XPATH, "//*[contains(text(),'DynamicCRM')]")


    crm_view_details_button = (By.XPATH, "//usi-ms-dynamics-crm-widget//button"
                                         "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")

    """ Jira Ticket """
    jira_integrate_button = (By.XPATH, "//usi-jira-widget//button"
                                       "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    jira_name = (By.XPATH, "//input[@id='name']")
    jira_email = (By.XPATH, "//input[@id='email']")
    jira_url = (By.XPATH, "//input[@id='jira_url']")
    api_token = (By.XPATH, "//textarea[@id='api_token']")

    jira_projects = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-tasks font-sm ml-1']")
    jira_view_details = (By.XPATH, "//usi-jira-widget//button"
                                   "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    created_jira = (By.XPATH, "//*[contains(text(),'JiraTest')]")

    """ BMC Helix Integration """
    integrate_bmc_helix = (By.XPATH, "//usi-bmc-helix-widget"
                                     "//button[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    cmdb_button = (By.XPATH, "//label[normalize-space()='CMDB']")
    bmc_name = (By.XPATH, "//input[@id='name']")
    bmc_username = (By.XPATH, "//input[@id='username']")
    bmc_password = (By.XPATH, "//input[@id='password']")
    cmdb_url = (By.XPATH, "//input[@id='cmdb_url']")
    dataset = (By.XPATH, "//select[@id='dataset']")
    sync_existing_devices = (By.XPATH, "//label[normalize-space()='Sync Existing Devices']")
    bmc_unity_one_device_type = (By.XPATH, "//select[@class='form-control ng-pristine ng-invalid ng-touched']")
    bmc_helix_resource_type = (By.XPATH, "//select[@formcontrolname='resource_type']")
    unity_one_attribute_map = (By.XPATH, "//select[@formcontrolname='unity_attr']")
    bmc_helix_attribute_map = (By.XPATH, "//select[@formcontrolname='resource_type']")
    bmc_default_value = (By.XPATH, "//select[@formcontrolname='resource_type']")
    expand_bmc = (By.XPATH, "//button[@class='action-icons fa fa-angle-down section-name-three']")
    save_and_next_button = (By.XPATH, "//button[normalize-space()='Save & Next']")
    bmc_view_details = (By.XPATH, "//usi-bmc-helix-widget//button"
                                  "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    history_button = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-history font-sm ml-1']")
    edit_bmc_helix_button = (By.XPATH, "//tbody/tr[2]/td[9]/button[1]")
    delete_bmc_helix_button = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]/usi-bmc-helix[1]"
                                         "/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/table[1]/"
                                         "tbody[1]/tr[1]/td[9]/button[3]")
    find_history = (By.XPATH, "//*[contains(text(),'History')]")
    created_bmc_helix = (By.XPATH, "//*[contains(text(),'test')]")

    """ Manage Engine Locators"""
    # integrate_manage_engine = (By.XPATH, "//div[@class='col-3 mt-3']//button"
    #                                      "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    name = (By.XPATH, "//input[@id='name']")
    client_secret = (By.XPATH, "//input[@id='client_secret']")
    client_code = (By.XPATH, "//input[@id='client_code']")

    """ LDAP Locator """
    integrate_ldap = (By.XPATH, "//usi-ldap-widget//button"
                               "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    ldap_url = (By.XPATH, "//input[@id='ldap_url']")
    ldap_username = (By.XPATH, "//input[@id='username']")
    ldap_password = (By.XPATH, "//input[@id='password']")
    domain_name = (By.XPATH, "//input[@id='dc']")
    ldap_view_detail = (By.XPATH, "//usi-ldap-widget//button"
                                  "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    support_ticket = (By.XPATH, "//tbody/tr[1]/td[4]/button[4]")
    ldap_edit_button = (By.XPATH, "//tbody/tr[1]/td[4]/button[1]")
    delete_ldap = (By.XPATH, "//tbody/tr[3]/td[4]/button[3]")

    """ Import File data from External file"""

    integrate_upload_file = (By.XPATH, "//usi-import-data-widget//button"
                                       "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    account_name = (By.XPATH, "//select[@formcontrolname='account_name']")
    account_id = (By.XPATH, "//select[@formcontrolname='account_name']")
    import_description = (By.XPATH, "//input[@id='description']")
    select_file_upload = (By.XPATH, "//span[@class='font-sm']")
    upload_file_view_details = (By.XPATH, "//usi-import-data-widget//button"
                                          "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    download_file = (By.XPATH, "//button[@tooltip='Download']")
    delete_file = (By.XPATH, "//tbody/tr[2]/td[8]/button[2]")

    """ Locator related on OnTap """

    integrate_ontap = (By.XPATH, "//usi-ontap-widget//button[@class='action-icons "
                                 "mb-0 fas fa-tools font-sm ml-1 pull-right']")
    host_url = (By.XPATH, "//input[@id='host_url']")
    data_centre = (By.XPATH, "//select[@id='dcId']")
    collector = (By.XPATH, "//select[@id='collectoruuid']")

    """ All Event Ingestion locator defined below """
    nagios_integrate_button = (By.XPATH, "//usi-event-ingestion-nagios-widget//button"
                                         "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    event_ingestion_name = (By.XPATH, "//input[@id='name']")
    event_ingestion_type = (By.XPATH, "//select[@id='ingestion_type']")
    event_ingestion_host_url = (By.XPATH, "//input[@id='host_identity']")
    nagios_view_details = (By.XPATH, "//usi-event-ingestion-nagios-widget//button"
                                     "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    add_instance = (By.XPATH, "//button[@class='btn btn-pill btn-sm btn-warning px-3 font-500']")
    download_nagios_script = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]/"
                                        "usi-event-ingestion-nagios[1]/div[1]/div[1]/div[1]/div[1]/div["
                                        "1]/div[2]/table[1]/tbody[1]/tr[1]/td[5]/a[1]")
    copy_to_clipboard = (By.XPATH, "//body[1]/app-root[1]/app-main[1]/div[1]/main[1]/div[1]/usi-event-"
                                   "ingestion-nagios[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/table"
                                   "[1]/tbody[1]/tr[1]/td[5]/button[4]")
    edit_nagios = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-pencil-alt font-sm ml-1']")
    delete_instance = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-trash-alt font-sm ml-1']")
    cancel_success_message = (By.XPATH, "//span[@aria-hidden='true']")
    enable_instance = (By.XPATH, "//button[@class='action-icons mb-0 font-sm ml-1 fa-toggle-on fas']")
    disable_instance = (By.XPATH, "//button[@class='action-icons mb-0 font-sm ml-1 fa-toggle-off fas']")

    integrate_azure_monitor = (By.XPATH, "//usi-event-ingestion-azure-widget//button"
                                         "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    azure_monitor_subscription_id = (By.XPATH, "//input[@id='host_identity']")
    integrate_zabbix = (By.XPATH, "//usi-event-ingestion-zabbix-widget//button"
                                  "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    zabbix_url = (By.XPATH, "//input[@id='host_identity']")

    add_zabbix_instance = (By.XPATH, "//button[@class='btn btn-pill btn-sm btn-warning mx-2 px-3 font-500']")
    download_zabbix_script = (By.XPATH, "//a[@class='action-icons mb-0 btn btn-primary btn-sm ml-1']")
    copy_to_clipboard_zabbix = (By.XPATH, "//button[@class='action-icons mb-0 fas fa-key font-sm ml-1']")
    created_zabbix_instance = (By.XPATH, "//*[contains(text(),'Test Zabbix')]")
    view_zabbix_details = (By.XPATH, "//usi-event-ingestion-zabbix-widget//button"
                                     "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")

    integrate_amazon_instance = (By.XPATH, "//usi-event-ingestion-aws-widget//button"
                                           "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")

    error_message = (By.XPATH, "//div[@class='invalid-credentials ng-star-inserted']")
    amazon_view_details = (By.XPATH, "//usi-event-ingestion-aws-widget//button"
                                     "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    integrate_oracle_instance = (By.XPATH, "//usi-event-ingestion-oci-widget//button"
                                           "[@class='action-icons mb-0 fas fa-tools font-sm ml-1 pull-right']")
    delete_oracle = (By.XPATH, "//tbody/tr[1]/td[5]/button[3]")
    oracle_view_details = (By.XPATH, "//usi-event-ingestion-oci-widget//button"
                                     "[@class='action-icons mb-0 fas fa-eye font-sm ml-1 pull-right']")
    discover_resources = (By.XPATH, "//label[normalize-space()='Discover Resources']")
    manage_account = (By.XPATH, "//label[normalize-space()='Manage Account']")

    def click_integrate_button(self):
        self.click(self.integrate_button)

    def click_vcloud_director_integration_button(self):
        self.click(self.vcloud_director_integration)

    def verify_integration_page(self):
        return self.find(*self.private_cloud_exists)

    def click_view_details(self):
        self.click(self.esxi_view_details_page)

    def click_search_keyword(self):
        self.click(self.search_keyword)

    def esxi_enter_keyword(self, search_keyword):
        self.set(self.search_keyword, search_keyword)

    def verify_esxi_cloud(self):
        return self.find(*self.cloud_controller_esxi)

    def click_vcloud_director_view_details(self):
        self.click(self.vcloud_director_view_details)
        self.click(self.vcloud_director_view_details)

    def verify_vcloud_director(self):
        return self.find(*self.cloud_controller_vcloud_director)

    def click_vmware_vcentre_integration_button(self):
        self.click(self.vmware_vcentre_integration_button)

    def click_vmware_view_details_button(self):
        self.click(self.vmware_vcentre_view_details)

    def verify_vmware_vcentre_view_(self):
        return self.find(*self.cloud_controller_vmware)

    def click_united_private_cloud_integration_button(self):
        self.click(self.united_private_cloud_vcntre_integration)

    def click_united_private_cloud_view_detail(self):
        self.click(self.united_view_details)

    def verify_united_private_cloud(self):
        return self.find(*self.united_private_cloud)

    """  All the locator function related to Azure Account have below"""

    def click_azure_account_integration_button(self):
        self.click(self.azure_account_integration_button)

    def click_azure_name(self):
        self.click(self.azure_name)

    def enter_azure_name(self, azure_name):
        self.set(self.azure_name, azure_name)

    def click_discover_resources_checkbox(self):
        self.click(self.discover_resources)

    def click_manage_account(self):
        self.click(self.manage_account)

    def click_client_id(self):
        self.click(self.azure_client_id)

    def enter_azure_client_id(self, azure_client_id):
        self.set(self.azure_client_id, azure_client_id)

    def click_tenant_id(self):
        self.click(self.azure_tenant_id)

    def enter_tenant_id(self, azure_tenant_id):
        self.set(self.azure_tenant_id, azure_tenant_id)

    def click_secret_id(self):
        self.click(self.azure_secret_id)

    def enter_client_secret(self, azure_secret_id):
        self.set(self.azure_secret_id, azure_secret_id)

    def click_subscription_id(self):
        self.click(self.azure_subscription_id)

    def enter_subscription_id(self, azure_subscription_id):
        self.set(self.azure_subscription_id, azure_subscription_id)

    def click_next_button(self):
        self.click(self.next_button)

    def click_resource_services(self):
        self.click(self.resource_services)

    def click_manage_checkbox(self):
        self.click(self.manage_checkbox)

    def click_azure_integration(self):
        self.click(self.azure_ad_integration)

    def click_azure_attribute_mapping_resources(self):
        self.click(self.azure_ad_resource_type)

    def click_unity_one_entity(self):
        self.click(self.azure_ad_unity_attribute)

    def click_azure_entity(self):
        self.click(self.azure_ad_entity)

    def click_add_condition(self):
        self.click(self.add_azure_condition)

    def click_custom_services(self):
        self.click(self.custom_services)

    def click_save_schedule_history(self):
        self.click(self.save_schedule_history)

    def click_schedule_and_manage_history(self):
        self.click(self.save_and_schedule_history)

    def cancel_button(self):
        self.click(self.cancel_integration)

    """ All the Locator function related to AWS account have below"""

    def click_aws_view_details_page(self):
        self.click(self.aws_view_details_button)

    def click_aws_integration_button(self):
        self.click(self.aws_integration_button)

    def click_aws_account_name(self):
        self.click(self.aws_account_name)

    def enter_aws_name(self, aws_account_name):
        self.set(self.aws_account_name, aws_account_name)

    def click_access_key(self):
        self.click(self.aws_access_key)

    def enter_access_key(self, aws_access_key):
        self.set(self.aws_access_key, aws_access_key)

    def click_secret_key(self):
        self.click(self.aws_secret_key)

    def enter_secret_key(self, aws_secret_key):
        self.set(self.aws_secret_key, aws_secret_key)

    def verify_success_message(self):
        return self.find(*self.success_message)

    def click_aws_sync_now(self):
        self.click(self.aws_sync_now)

    def click_schedule_history_button(self):
        self.click(self.schedule_history_button)

    def verify_sync_now_pending(self):
        self.find(*self.schedule_history_pending)

    def verify_sync_now_success(self):
        self.find(*self.schedule_history_success)

    def verify_sync_now_failure(self):
        self.find(*self.schedule_history_failure)

    def click_close_schedule_history(self):
        self.click(self.close_schedule_history)

    def click_change_api_key(self):
        self.click(self.change_api_key)

    def click_submit_button(self):
        self.click(self.submit_button)

    def click_cancel_button(self):
        self.click(self.cancel_delete_data)

    def click_edit_button(self):
        self.click(self.edit_button)

    def click_delete_button(self):
        self.click(self.delete_button)

    def click_cancel_delete_button(self):
        self.click(self.cancel_delete_data)

    def click_confirm_delete_button(self):
        self.click(self.confirm_delete)

    def verify_action_colum(self):
        self.find(*self.actions)

    def click_cancel_change_api(self):
        self.click(self.cancel_button)

    def click_refresh_button(self):
        self.click(self.refresh_page)

    def click_back_button(self):
        self.click(self.back_button)

    def verify_aws_image(self):
        self.find(*self.aws_image)

    def click_google_account_integration(self):
        self.click(self.google_cloud_integration)

    def click_google_account_name(self):
        self.click(self.google_account_name)

    def enter_google_account_name(self, google_account_name):
        self.set(self.google_account_name, google_account_name)

    def click_google_account_email(self):
        self.click(self.google_account_email)

    def enter_google_account_email(self, google_account_email):
        self.set(self.google_account_email, google_account_email)

    def click_service_account_info(self):
        self.click(self.service_account_info)

    def enter_services_account_name(self, service_account_info):
        self.set(self.service_account_info, service_account_info)

    def select_google_cloud_region(self):
        self.click(self.select_region)

    def click_show_inventory(self):
        self.click(self.show_inventory)

    def verify_vm_page(self):
        return self.find(*self.check_vm_page)

    def click_snapshot(self):
        self.click(self.snap_shot_page)

    def click_more_option(self):
        self.click(self.more_option)

    def verify_snapshot_pages(self):
        return self.find(*self.verify_snapshot_page)

    def click_container_page(self):
        self.click(self.containers_page)

    def verify_container_page(self):
        return self.find(*self.verify_containers)

    def click_gcp_back_button(self):
        self.click(self.gcp_back_button)

    def click_oci_view_details_button(self):
        self.click(self.oci_view_details_button)

    def click_add_billing_button(self):
        self.click(self.add_billing_details)

    def click_billing_account(self):
        self.click(self.billing_account)

    def click_dataset(self):
        self.click(self.select_dataset)

    def click_support_ticket_button(self):
        self.click(self.support_ticket_button)

    def click_description(self):
        self.click(self.description)

    def enter_description(self, description):
        self.set(self.description, description)

    def click_create_ticket(self):
        self.click(self.create_ticket_button)

    def click_edit_oci_button(self):
        self.click(self.edit_oci_cloud)

    def integrate_oci_cloud(self, account_name, user_id, tenancy_id, san_jose_location, fingerprint):
        log = self.get_logger()

        self.click(self.integrate_oracle_cloud)
        self.set(self.oracle_account_name, account_name)
        log.info(f"Selected Oracle name and set name: {account_name}")

        self.set(self.oracle_user_id, user_id)
        self.set(self.oracle_tenancy_id, tenancy_id)

        self.wait_for_element_visible(self.oracle_region, 10)
        self.click(self.oracle_region)
        time.sleep(1)
        self.click(self.oracle_search_keyword)
        self.wait_for_element_visible(self.oracle_search_keyword, 10)
        self.set(self.oracle_search_keyword, san_jose_location)
        time.sleep(1)
        self.click(self.san_josh_location)

        self.set(self.oracle_fingerprint, fingerprint)

    def upload_private_key(self, private_key_path):
        file_input_path = self.find(*self.oracle_private_key)
        file_input_path.send_keys(private_key_path)

    def verify_oracle_account(self):
        self.find(*self.created_oci_cloud)

    def verify_oci_cloud_resource(self):
        log = self.get_logger()
        log.info("Verify OCi resouorce details shown below")
        self.click(self.oci_view_details)
        created_oci = self.find(*self.created_oci_cloud)
        assert created_oci.is_displayed(), "Oci CLoud not found"

        self.click(self.created_oci_cloud)
        resources = self.find(*self.verify_resources)
        assert resources.is_displayed(), "Resources are not found"

        self.click(self.back_button_oci_page)
        return created_oci, resources

    def click_oci_sync_now(self):
        self.click(self.sync_now)

    def click_schedule_history(self):
        self.click(self.oci_schedule_history)

    def click_fingerprint(self):
        self.click(self.oracle_fingerprint)

    def enter_fingerprint(self, fingerprint):
        self.set(self.oracle_fingerprint, fingerprint)

    def click_azure_view_details(self):
        self.click(self.azure_view_details)

    def verify_azure_cloud(self):
        azure = self.find(*self.created_azure_cloud)
        self.click(self.created_azure_cloud)
        return azure

    def verify_azure_resources_page(self):
        return self.find(*self.resources_page)

    """ Service Now Integration are defined below"""

    def integrate_service_now_tool(self, name, instance_url, username, password):
        log = self.get_logger()
        log.info("Service now is start to integrate ")
        self.wait_for_element_visible(self.integrate_service_now, 10)
        self.click(self.integrate_service_now)
        self.set(self.service_now_name, name)
        self.set(self.instance_url, instance_url)
        self.set(self.username, username)
        self.set(self.password, password)

        self.click(self.check_itsm)
        self.click(self.check_cmdb)
        self.click(self.allow_delete)
        self.click(self.default_checkbox)
        self.click(self.save_and_next)

        self.wait_for_element_visible(self.sync_devices, 15)
        try:
            self.click(self.sync_devices)
        except NoSuchElementException:
            self.click(self.sync_devices)
        self.click(self.unity_one_device_type)
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.click(self.service_now_resource_type)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.click(self.unity_attribute_mapping)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.click(self.service_now_attribute_mapping)
        for _ in range(13):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        self.click(self.submit_button)

    def click_service_now_view_details(self):
        self.click(self.service_now_view_details)

    def click_go_to_ticket_page(self):
        self.click(self.go_to_ticket_management)

    def verify_ticket_creation(self):
        ticket = self.find(*self.verify_ticket)
        assert ticket.is_displayed(), "No ticket found"

    def click_history_button(self):
        self.click(self.history_icon)

    def click_cancel_history(self):
        self.click(self.cancel_history)

    """ Integrate Dynamic CRM"""
    def integrate_dynamic_crm(self, name, crm_url, client_id, tenant_id, account_id, username, password):
        self.wait_for_element_visible(self.integrate_crm, 10)
        self.click(self.integrate_crm)
        self.set(self.crm_name, name)
        self.set(self.crm_url, crm_url)
        self.set(self.client_id, client_id)
        self.set(self.tenant_id, tenant_id)
        self.set(self.crm_account_id, account_id)
        self.click(self.access_type)
        action = ActionChains(self.driver)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(
            Keys.ENTER
        )
        action.perform()
        time.sleep(1)

        self.set(self.crm_username, username)
        self.set(self.crm_password, password)
        self.click(self.default_checkbox)
        self.click(self.submit_button)

    def search_crm_and_check_ticket_page(self, search_keyword):
        self.click(self.crm_view_details_button)
        self.wait_for_element_visible(self.search_keyword, 10)
        self.click(self.search_keyword)
        self.set(self.search_keyword, search_keyword)
        self.wait_for_element_visible(self.created_crm, 10)
        crm_account = self.find(*self.created_crm)

        assert crm_account.is_displayed(), 'CRM account is not verified'

        self.wait_for_element_clickable(self.go_to_ticket_management, 10)
        self.click(self.go_to_ticket_management)
        time.sleep(2)

        verify_ticket = self.find(*self.verify_ticket)
        assert verify_ticket.is_displayed(), "No Ticket found"

    def click_crm_view_details_button(self):
        self.click(self.crm_view_details_button)

    def enter_crm_password(self, crm_password):
        self.set(self.crm_password, crm_password)

    def integrate_jira_account(self, jira_name, jira_email, jira_url, api_token):
        self.click(self.jira_integrate_button)
        self.set(self.jira_name, jira_name)
        self.set(self.jira_email, jira_email)
        # self.click(self.access_type)
        self.set(self.jira_url, jira_url)
        self.set(self.api_token, api_token)
        self.click(self.default_checkbox)

        self.click(self.submit_button)
        assert self.verify_success_message().is_displayed(), "Couldn't Integrate Jira account"

        time.sleep(2)
        # self.click(self.jira_projects)
        self.click(self.submit_button)
        assert self.verify_success_message().is_displayed(), "Couldn't accept "

    def click_jira_view_details(self):
        self.click(self.jira_view_details)

    def click_jira_projects(self):
        self.click(self.jira_projects)

    def verify_created_jira_account(self):
        return self.find(*self.created_jira)

    def updated_service_now_tool(self, password):
        log = self.get_logger()
        log.info("Service now is start to integrate ")
        self.set(self.password, password)
        # self.click(self.check_itsm)
        # self.click(self.check_cmdb)
        # self.click(self.allow_delete)
        # self.click(self.default_checkbox)
        self.click(self.save_and_next)

        self.wait_for_element_visible(self.sync_devices, 15)
        try:
            self.click(self.sync_devices)
        except NoSuchElementException:
            self.click(self.sync_devices)
        self.click(self.unity_one_device_type)
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.click(self.service_now_resource_type)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.click(self.unity_attribute_mapping)
        for _ in range(2):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.click(self.service_now_attribute_mapping)
        for _ in range(13):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)
        self.click(self.submit_button)

    def click_edit_service_now_button(self):
        self.click(self.service_edit_button)

    def integrate_ldap_user(self, ldap_url, username, password, domain_name):
        log = self.get_logger()
        log.info("Test cases started")

        self.click(self.integrate_ldap)

        self.set(self.ldap_url, ldap_url)
        self.set(self.ldap_username, username)
        self.set(self.ldap_password, password)
        self.set(self.domain_name, domain_name)

        self.click_submit_button()

        assert self.verify_success_message().is_displayed(), "Couldn't integrate LDAP user"

    def test_click_ldap_view_detail(self):
        log = self.get_logger()
        log.info("Test cases started")
        self.click(self.ldap_view_detail)
        self.click(self.support_ticket)

    def click_ldap_view_details(self):
        self.click(self.ldap_view_detail)

    def click_edit_ldap_user(self):
        self.click(self.ldap_edit_button)

    def click_delete_ldap_user(self):
        self.click(self.delete_ldap)

    def integration_bmc_helix(self, name, username, password, cmdb_url):
        log = self.get_logger()
        log.info("Test execution started")
        self.wait_for_element_visible(self.integrate_bmc_helix, 10)
        self.click(self.integrate_bmc_helix)
        self.set(self.bmc_name, name)
        self.click(self.cmdb_button)
        self.set(self.bmc_username, username)
        self.set(self.bmc_password, password)
        self.set(self.cmdb_url, cmdb_url)

        self.click(self.save_and_next)

        time.sleep(2)
        self.click(self.dataset)
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_UP)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

    def click_sync_existing_devices(self):
        self.click(self.sync_existing_devices)

    def click_unity_one_device_type_resource(self):
        self.click(self.bmc_unity_one_device_type)
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

    def click_bmc_helix_resource_type_unity_one_bmc_helix(self):
        self.click(self.bmc_helix_resource_type)
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_UP)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.wait_for_element_visible(self.unity_one_attribute_map, 10)
        self.click(self.unity_one_attribute_map)
        for _ in range(1):
            action.send_keys(Keys.ARROW_UP)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.wait_for_element_visible(self.bmc_helix_attribute_map, 10)
        self.click(self.bmc_helix_attribute_map)
        action.send_keys(Keys.ARROW_UP)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.click(self.add_azure_condition)

        self.wait_for_element_visible(self.unity_one_attribute_map, 10)
        self.click(self.unity_one_attribute_map)
        for _ in range(1):
            action.send_keys(Keys.ARROW_UP)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.wait_for_element_visible(self.bmc_helix_attribute_map, 10)
        self.click(self.bmc_helix_attribute_map)
        action.send_keys(Keys.ARROW_UP)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

        self.click(self.submit_button)

        assert self.verify_success_message().is_displayed(), "Couldn't integrate Something went wrong"

    def click_integrate_file_upload(self):
        self.click(self.integrate_upload_file)

    def select_account_name(self):
        self.click(self.account_name)
        action = ActionChains(self.driver)
        for _ in range(1):
            action.send_keys(Keys.ARROW_UP)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

    def select_account_id(self):
        self.click(self.account_id)
        action = ActionChains(self.driver)
        # for _ in range(0):
        action.send_keys(Keys.ARROW_DOWN)
        action.send_keys(Keys.ENTER)
        action.perform()
        time.sleep(1)

    def enter_description_import_file(self, description):
        self.set(self.import_description, description)

    def click_upload_file(self):
        self.click(self.select_file_upload)

    def select_upload_profile(self, file_path):
        self.set(self.select_file_upload, file_path)

    def click_integrate_ontap(self):
        self.click(self.integrate_ontap)

    def enter_ontap_name(self, name):
        self.set(self.name, name)

    def enter_host_url(self, url):
        self.set(self.host_url, url)

    def enter_ontap_username(self, username):
        self.set(self.username, username)

    def enter_ontap_password(self, password):
        self.set(self.password, password)

    def select_data_centre(self):
        self.click(self.data_centre)

    def select_collector(self):
        self.click(self.collector)

    def click_upload_file_view_details(self):
        self.click(self.upload_file_view_details)

    def click_download_upload_file(self):
        self.click(self.download_file)

    def click_delete_upload_file(self):
        self.click(self.delete_file)

    def click_bmc_helix_view_details(self):
        self.click(self.bmc_view_details)

    def click_bmc_history_button(self):
        self.click(self.history_button)

    def verify_history_page(self):
        return self.find(*self.find_history)

    def click_update_bmc_helix(self):
        self.click(self.edit_bmc_helix_button)

    def click_delete_bmc_helix(self):
        self.click(self.delete_bmc_helix_button)

    def verify_created_bmc_helix(self):
        return self.find(*self.created_bmc_helix)

    def click_save_and_next_button(self):
        self.click(self.save_and_next_button)

    def click_save_button(self):
        self.click(self.save_button)

    def click_integrate_nagios_instance(self):
        self.click(self.nagios_integrate_button)

    def enter_name(self, event_ingestion_name):
        self.set(self.event_ingestion_name, event_ingestion_name)

    def select_ingestion_type(self):
        self.click(self.event_ingestion_type)

    def enter_ingestion_host_url(self, event_ingestion_host_url):
        self.set(self.event_ingestion_host_url, event_ingestion_host_url)

    def add_instance_account_(self):
        self.click(self.add_instance)

    def click_download_script(self):
        self.click(self.download_nagios_script)

    def click_copy_to_clipboard(self):
        self.click(self.copy_to_clipboard)

    def click_nagios_delete_button(self):
        self.click(self.delete_instance)

    def click_cancel_success_message(self):
        self.click(self.cancel_success_message)

    def click_enable_button(self):
        self.click(self.enable_instance)

    def click_disable_instance(self):
        self.click(self.disable_instance)

    def click_nagios_view_details_button(self):
        self.click(self.nagios_view_details)

    def click_edit_nagios_instance(self):
        self.click(self.edit_nagios)

    def integrate_azure_monitor_event(self):
        self.click(self.integrate_azure_monitor)

    def enter_azure_subscription_id(self, subscription_id):
        self.set(self.azure_monitor_subscription_id, subscription_id)

    def click_zabbix_integration(self):
       self.click(self.integrate_zabbix)

    def enter_zabbix_url(self, zabbix_url):
        self.set(self.zabbix_url, zabbix_url)

    def click_add_zabbix_instance(self):
        self.click(self.add_zabbix_instance)

    def click_download_zabbix_script(self):
        self.click(self.download_zabbix_script)

    def click_zabbix_copy_to_clipboard(self):
        self.click(self.copy_to_clipboard_zabbix)

    def verify_created_zabbix_instance(self):
        return self.find(*self.created_zabbix_instance)

    def click_zabbix_view_details_button(self):
        self.click(self.view_zabbix_details)

    def click_integrate_amazon_instance(self):
        self.click(self.integrate_amazon_instance)

    def verify_error_messages(self):
        return self.find(*self.error_message)

    def click_amazon_view_details_button(self):
        self.click(self.amazon_view_details)

    def click_integrate_oci_instance(self):
        self.click(self.integrate_oracle_instance)

    def click_oracle_delete_button(self):
        self.click(self.delete_oracle)

    def click_oracle_view_details_button(self):
        self.click(self.oracle_view_details)

    def click_azure_next_button(self):
        self.click(self.azure_next_button)

    def click_cancel_schedule_history(self):
        self.click(self.cancel_schedule_button)

    def verify_aws_history_button(self):
        return self.find(*self.verify_cancel_history_page)
































