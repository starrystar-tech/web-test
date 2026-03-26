import time
from common import logger
from common import driverUtil


class CaseUtil(driverUtil.DriverUtil):
    logger = logger.Logger().getLogger()

    def run_case(self,sheet_case):
        file_name = sheet_case['file_name']
        sheet_name = sheet_case['sheet_name']
        self.logger.info(f"---------执行文件<{file_name}>，用例<{sheet_name}>---------")
        data = sheet_case['data']

        for d in data:
            if len(d) < 6:
                self.logger.error("列数%s不匹配，预期6" % len(d))
                raise Exception("列数%s不匹配，预期6" % len(d))

            locator = (d[3],d[2])
            action = d[1]

            action_functions = {
                '点击': self.click_action,
                '输入': self.input_action,
                '停留': self.wait_action,
                '清除内容': self.clear_action,
                '打开网址': self.open_url_action,
                '获取文本': self.get_text_action,
                '获取属性': self.get_attribute_action,
                '获取网页标题': self.get_title_action,
                '获取url': self.get_current_url_action,
                '是否存在元素': self.check_element_exist,
                '是否选择元素': self.check_element_selected,
                '标题为': self.check_title,
                '标题包含': self.check_title_contains,
                '元素名称为': self.check_text_in_element,
                '元素值为': self.check_value_in_element,
                '聚焦元素': self.focus_element_action,
                '滚动顶部': self.scroll_top_action,
                '滚动底部': self.scroll_end_action,
                '下标查找': self.select_by_index_action,
                '值查找': self.select_by_value_action,
                '文本查找': self.select_by_text_action,
                '鼠标移至': self.move_to_element_action,
                '切换iframe': self.switch_iframe_action,
                '回退': self.back_action,
                '刷新': self.refresh_action,
                '关闭浏览器': self.quit_action,
                '回车': self.enter_action,
                '截屏': self.screen_action,
                '切换窗口': self.switch_windows,
                '查找截屏': self.check_screen
            }

            if action in action_functions:
                action_functions[action](locator,d)
            else:
                raise Exception(f"不支持的动作，{d}")

    def click_action(self,locator,d):
        if not self.click(locator) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def input_action(self,locator,d):
        if not self.send_keys(locator,text=d[4]) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def clear_action(self,locator,d):
        if not self.clear(locator) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def wait_action(self,locator,d):
        if d[4] is not None and (isinstance(d[4], float) or isinstance(d[4], int)):
            time.sleep(float(d[4]))

    def open_url_action(self,locator,d):
        self.get(d[4])

    def get_text_action(self,locator,d):
        if self.get_text(locator) is None and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def get_attribute_action(self,locator,d):
        if self.get_attribute(locator,d[4]) is None and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def get_title_action(self,locator,d):
        self.get_title()

    def get_current_url_action(self,locator,d):
        self.get_current_url()

    def check_element_exist(self,locator,d):
        if not self.is_element_exist(locator) and d[5] == '中断':
            self.get_screen()
            raise Exception(f"步骤异常，{d}")

    def check_element_selected(self,locator,d):
        if not self.is_selected(locator) and d[5] == '中断':
            raise AssertionError(f"步骤异常，{d}")

    def check_title(self,locator,d):
        if not self.is_title(_title=d[4]) and d[5] == '中断':
            raise AssertionError(f"步骤异常，{d}")

    def check_title_contains(self,locator,d):
        if not self.is_title_contains(_title=d[4]) and d[5] == '中断':
            raise AssertionError(f"步骤异常，{d}")

    def check_text_in_element(self,locator,d):
        if not self.is_text_in_element(locator,_text=d[4]) and d[5] == '中断':
            raise AssertionError(f"步骤异常，{d}")

    def check_value_in_element(self,locator,d):
        if not self.is_value_in_element(locator,_value=d[4]) and d[5] == '中断':
            raise AssertionError(f"步骤异常，{d}")

    def focus_element_action(self,locator,d):
        if not self.js_focus_element(locator) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def scroll_top_action(self,locator,d):
        if not self.js_scroll_top() and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def scroll_end_action(self,locator,d):
        if not self.js_scroll_end() and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def select_by_index_action(self,locator,d):
        if not self.select_by_index(locator,index=int(d[4])) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def select_by_value_action(self,locator,d):
        if not self.select_by_value(locator,d[4]) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def select_by_text_action(self,locator,d):
        if not self.select_by_text(locator,d[4]) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def move_to_element_action(self,locator,d):
        if not self.move_to_element(locator) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def switch_iframe_action(self,locator,d):
        if not self.switch_iframe(d[4]) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def back_action(self,locator,d):
        self.back()

    def refresh_action(self,locator,d):
        self.refresh()

    def quit_action(self,locator,d):
        self.quit()

    def enter_action(self,locator,d):
        self.enter()

    def screen_action(self,locator,d):
        self.screen()

    def switch_windows(self,locator,d):
        if not self.switch_window(_window_num=d[4]) and d[5] == '中断':
            raise Exception(f"步骤异常，{d}")

    def check_screen(self,locator,d):
        if self.is_element_exist(locator):
            self.get_screen()
            if d[5] == '中断':
                raise Exception(f"步骤异常，{d}")