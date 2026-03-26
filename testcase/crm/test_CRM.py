import allure
from testcase.caseInit import CaseInit


@allure.feature("CRM")
class TestCRM:

    @classmethod
    @allure.story("初始化")
    def setup_class(cls):
        cls.run = CaseInit()

    @classmethod
    @allure.story("关闭浏览器")
    def teardown_class(cls):
        cls.run.close_browser()

    @allure.story("登录")
    def test_crm_login(self):
        self.run.run_case('crm')

