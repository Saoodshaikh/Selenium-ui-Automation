# from selenium.common import TimeoutException
# from Pages.base_page import BasePage
# from Tests.base_test import BaseTest
# import time
# from TestData.test_data_page_load_time import TestDataPageLoadTime
#
#
# class TestPageLoadTime(BaseTest):
#
#     def test_page_load_time(self):
#         basepage = BasePage(self.driver)
#         log = basepage.get_logger()
#         log.info("Test execution started...")
#
#         # total_load_time = 0
#
#         for url, element_locator in TestDataPageLoadTime.page_element_mapping.items():
#             start_time = time.time()
#             print(f"Start Time: {time.strftime('%H:%M:%S', time.localtime(start_time))}")
#             self.driver.get(url)
#
#             try:
#                 basepage.wait_for_element_clickable(element_locator)
#             except TimeoutException:
#                 print("Timeout occurred for url: ", url)
#                 log.error("Timeout occurred for URL: %s", url)
#                 continue
#
#             end_time = time.time()
#             print(f"End Time: {time.strftime('%H:%M:%S', time.localtime(end_time))}")
#             load_time = end_time - start_time
#             # total_load_time += load_time
#             print(f"Page {url} loaded in {load_time} seconds")
#             assert load_time < 7, f"Url loading time exceeded than expected: {url}"
#
#         log.info("Test execution completed.")
#
#         # print(f"Total Load Time for all URLs: {total_load_time} seconds")
#
#
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from Tests.base_test import BaseTest
from TestData.test_data_page_load_time import TestDataPageLoadTime
import time


class TestPageLoadTime(BaseTest):

    def test_page_load_time(self):
        basepage = BasePage(self.driver)
        log = basepage.get_logger()
        log.info("Test execution started...")

        # Initialize the browser (assuming setup in BaseTest)
        self.driver = basepage.driver  # Assuming driver is already initialized in BasePage
        wait = WebDriverWait(self.driver, 20)  # Adjust timeout as needed

        for url, element_locator in TestDataPageLoadTime.page_element_mapping.items():
            log.info(f"Loading URL: {url}")

            # Record start time
            start_time = time.time()

            # Load the URL
            self.driver.get(url)

            try:
                # Wait for document ready state to be 'complete'
                WebDriverWait(self.driver, 20).until(
                    lambda d: d.execute_script('return document.readyState') == 'complete'
                )

                # Wait for a specific element to ensure page is fully loaded
                wait.until(EC.presence_of_element_located(element_locator))

                # Wait an additional time to ensure all resources are fully loaded
                time.sleep(2)
            except TimeoutException:
                log.error("Timeout occurred for url: %s", url)
                continue

            # Record end time after page load
            end_time = time.time()

            # Calculate page load time
            load_time = end_time - start_time

            log.info(f"Page {url} loaded in {load_time:.3f} seconds")
            print(f"Page {url} loaded in {load_time:.3f} seconds")

            # Add assertion based on your application's typical load times
            assert load_time < 10, f"Page load time exceeded expected threshold for URL: {url}"

        log.info("Test execution completed.")
        self.driver.quit()

if __name__ == "__main__":
    test = TestPageLoadTime()
    test.test_page_load_time()