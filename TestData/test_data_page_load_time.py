from selenium.webdriver.common.by import By


class TestDataPageLoadTime:
    page_element_mapping = {
        "https://unity-alpha.unitedlayer.com/main#/unityview/root/dashboard": (By.XPATH, "//div[@class='col-md-2']//i[@class='fa fa-angle-right']"),
        "https://unity-alpha.unitedlayer.com/main#/unityview/monitoring/configuration": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/unityview/activitylogs": (By.XPATH, "//span[@class='fa fa-download']"),
        "https://unity-alpha.unitedlayer.com/main#/unityview/network": (By.XPATH, "//div[@class='vis-network']//canvas"),
        "https://unity-alpha.unitedlayer.com/main#/unitycloud/pccloud/7afe670a-ca22-4732-9381-b1a6dd6183db/summary": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/unitycloud/publiccloud/azure/dashboard": (By.XPATH, "//div[normalize-space()='Resources']"),
        "https://unity-alpha.unitedlayer.com/main#/unitycloud/datacenter/e7752cb8-c424-4b06-96a0-2d5668a2e05f/cabinets": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/unitycloud/devices/switches": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/unitycloud/network-infrastructure": (By.XPATH, "//select[@id='table-page-size']"),
        "https://unity-alpha.unitedlayer.com/main#/unitycloud/services/mesh": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/unitycloud/connect/vxc": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/services/aiml/summary": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/services/orchestration/tasks": (By.XPATH, "//button[normalize-space()='Add Task']"),
        "https://unity-alpha.unitedlayer.com/main#/services/catalog/all": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/services/greeenIT/usage": (By.XPATH, "//i[@class='fas fa-sync']"),
        "https://unity-alpha.unitedlayer.com/main#/cost-analysis/datacenter/summary": (By.XPATH, "//button[normalize-space()='Cost Planner']"),
        "https://unity-alpha.unitedlayer.com/main#/cost-analysis/cost-calculator": (By.XPATH, "//button[@class='btn btn-warning btn-sm pull-right mt-1']"),
        "https://unity-alpha.unitedlayer.com/main#/support/ticketmgmt/5b7add42-40bb-4f98-a1f5-cada4392bf90/dynamics-crm-tickets": (By.XPATH, "//button[normalize-space()='Create Ticket']")


    }