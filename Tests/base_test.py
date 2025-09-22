from multiprocessing.util import get_logger
import pytest
from pip._internal.utils.logging import setup_logging
from Pages.login_page import LoginPage
from TestData.test_data_login import TestDataLogin


@pytest.mark.usefixtures("initialize_driver")
class BaseTest:
    pass
