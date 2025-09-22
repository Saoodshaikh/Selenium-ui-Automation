from datetime import datetime
from pathlib import Path
import pytest
import pytest_html
from selenium import webdriver
from Pages.login_page import LoginPage
from TestData.test_data_login import TestDataLogin
# driver = None
import os
import traceback
import time
import base64


# @pytest.fixture(params=["chrome"])
# def initialize_driver(request):
#     global driver
#     if request.param == "chrome":
#         driver = webdriver.Chrome()
#     # elif request.param == "firefox":
#     #     driver = webdriver.Firefox()
#     # elif request.param == "edge":
#     #     driver = webdriver.Edge()
#     request.cls.driver = driver
#     print("Browser Name: ", request.param)
#     driver.implicitly_wait(10)
#     driver.get(TestDataLogin.url)
#     driver.maximize_window()
#     yield driver
#     driver.quit()

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser option: chrome, firefox, or edge")


@pytest.fixture
def initialize_driver(request):
    global driver
    browser = request.config.getoption("--browser").lower()
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_experimental_option('detach', True)
        # options.add_argument("--headless")
        # options.add_argument('--window-size=1920,1080')
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--headless")
        options.add_argument('--window-size=1920,1080')
        driver = webdriver.Firefox(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--headless")
        options.add_argument('--window-size=1920,1080')
        driver = webdriver.Edge(options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser}")
    request.cls.driver = driver
    print("Browser Name: ", browser)
    driver.implicitly_wait(10)
    driver.refresh()
    driver.get(TestDataLogin.url)
    driver.maximize_window()
    yield driver
    # driver.quit()


@pytest.fixture(autouse=True)
def login(initialize_driver):
    loginpage = LoginPage(initialize_driver)
    loginpage.log_into_application(TestDataLogin.email, TestDataLogin.password)
    actual_title = loginpage.get_title()
    expected_title = [TestDataLogin.homepage_title, "Unity"]
    assert actual_title in expected_title, "Page title does not match"


# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     rep = outcome.get_result()
#     if rep.when == 'call' and rep.failed:
#         now = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
#         driver.save_screenshot(f"fail_{now}.png")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    now = datetime.now()
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])
    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            test_name = sanitize_filename(item.nodeid)
            file_name = f"screenshot_{test_name}_{now.strftime('%S%H%d%m%Y')}.png"
            _capture_screenshot(file_name)
            if file_name:
                html = f'<div><img src="{file_name}" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>'
                extra.append(pytest_html.extras.html(html))
        report.extra = extra


def sanitize_filename(filename):
    # Replace characters not allowed in filenames with underscores
    return filename.replace("::", "_").replace("/", "_").replace("\\", "_").replace(" ", "_")


def _capture_screenshot(name):
    driver.get_screenshot_as_file(name)


def pytest_html_report_title(report):
    report.title = "Automation Report"