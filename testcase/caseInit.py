import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from common import handleUtil
from common import excelUtil
from config import Conf

class CaseInit:

    def __init__(self):
        chrome_driver_path = Conf.BASE_DIR + r"\tools\chromedriver.exe"
        service = Service(executable_path=chrome_driver_path)

        self.driver = webdriver.Chrome(service=service)
        self.case = handleUtil.CaseUtil(self.driver)
        self.excel_util = excelUtil.ExcelUtil()

    def run_case(self,file_name):
        testcase = self.excel_util.read_excel(file_name)
        for sheet in testcase:
            with allure.step(sheet['sheet_name']):
                self.case.run_case(sheet)

    def close_browser(self):
        self.driver.quit()
