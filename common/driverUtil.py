import allure
import platform
import time
import os

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from common import logger
from config import Conf


class DriverUtil:
    def __init__(self,driver):
        """
        #获取操作系统信息
        platform1 = platform.platform()  # 获取操作系统名称及版本号
        version = platform.version()  # 获取操作系统版本号
        architecture = platform.architecture()  # 获取操作系统的位数，('32bit', 'WindowsPE')
        machine = platform.machine()  # 计算机类型，'x86'
        node = platform.node()  # 计算机的网络名称
        processor = platform.processor()  # 计算机处理器信息
        """
        # uname = platform.uname()  # 包含上面所有信息汇总
        # print(uname)
        '''设置超时时间、睡眠间隔、重试次数'''
        self.logger = logger.Logger().getLogger()
        self.driver = driver
        self.timeout = 10
        self.t = 0.5
        self.action_retry = 2

    def get(self,url=''):
        # 访问网址
        self.driver.get(url)
        self.logger.info(f"访问网址：{url}")

    def quit(self):
        # 关闭浏览器
        self.driver.quit()
        self.logger.info("退出浏览器")

    def back(self):
        # 浏览器向后
        self.driver.back()
        self.logger.info("回退上一页")

    def refresh(self):
        # 刷新浏览器
        self.driver.refresh()
        self.logger.info("刷新浏览器")

    def findElement(self,locator):
        # 定位到元素，返回元素对象，没定位到，Timeout异常
        if not isinstance(locator,tuple):
            print('locator参数类型错误，必须传元祖类型：loc = ("id", "value")')
        else:
            try:
                self.logger.info(f"正在定位元素：方式->{locator[0]}, value值->{locator[1]}")
                locator = change_locator(locator)
                ele = WebDriverWait(self.driver,self.timeout,self.t).until(EC.presence_of_element_located(locator))
                return ele
            except:
                # self.get_screen()
                self.logger.error("定位元素超时，未定位到该元素")

    def findElements(self,locator):
        if not isinstance(locator,tuple):
            print('locator参数类型错误，必须传元祖类型：loc = ("id", "value")')
        else:
            try:
                self.logger.info(f"正在定位元素：方式->{locator[0]}, value值->{locator[1]}")
                locator = change_locator(locator)
                eles = WebDriverWait(self.driver,self.timeout,self.t).until(
                    EC.presence_of_all_elements_located(locator))
                return eles
            except:
                # self.get_screen()
                self.logger.error("定位元素超时，未定位到该元素")

    def click(self,locator):
        # 第一次点击失败后，再尝试点击，兼容上一步未完成页面加锁的场景
        clicked = False
        click_time = 0
        ele = self.findElement(locator)
        while not clicked:
            try:
                # 滚动到元素可见区域
                self.driver.execute_script("arguments[0].scrollIntoView(true);", ele)
                click_time = click_time + 1
                ele.click()
                clicked = True
                self.logger.info(f"点击元素：{str(locator)}")
                return True
            except:
                if click_time >= self.action_retry:
                    self.logger.error(f"点击元素{locator}失败")
                    self.get_screen()
                    return False
                else:
                    time.sleep(1)

    def send_keys(self,locator,text=''):
        sent = False
        send_time = 0
        ele = self.findElement(locator)
        while not sent:
            try:
                self.driver.execute_script("arguments[0].scrollIntoView(true);", ele)
                send_time = send_time + 1
                ele.send_keys(text)
                sent = True
                self.logger.info(f"输入文本：{text},元素：{locator}")
                return True
            except:
                if send_time >= self.action_retry:
                    self.logger.error(f"输入文本{text}异常！！元素：{locator}")
                    self.get_screen()
                    return False
                else:
                    time.sleep(1)

    def clear(self,locator):
        ele = self.findElement(locator)
        try:
            ele.clear()
            self.logger.info(f"清除元素{locator}成功")
            return True
        except:
            self.logger.error(f"清除元素{locator}失败")
            self.get_screen()
            return False

    def get_text(self,locator):
        # 获取文本
        self.logger.info(f"元素：{locator}，获取文本")
        ele = self.findElement(locator)
        try:
            t = ele.text
            self.logger.info("获取到文本：" + t)
            return t
        except:
            self.logger.error("获取文本失败，返回空字符串 ")
            self.get_screen()
            return None

    def get_attribute(self,locator,name):
        # 获取属性
        self.logger.info(f"元素：{locator}，获取属性：{name}")
        ele = self.findElement(locator)
        try:
            atr = ele.get_attribute(name)
            self.logger.info(f"获取到元素属性：{atr}")
            return atr
        except:
            self.logger.error(f"获取{name}属性失败，返回''")
            self.get_screen()
            return None

    def get_title(self):
        # 获取网页title
        self.logger.info(f"获取网页title：{self.driver.title}")
        return self.driver.title

    def get_current_url(self):
        # 获取当前url
        self.logger.info(f"获取当前url：{self.driver.current_url}")
        return self.driver.current_url

    def is_element_exist(self,locator):
        # 判断元素是否存在
        try:
            self.findElement(locator)
            self.logger.info(f"判断结果>>元素{locator}存在")
            return True
        except:
            self.logger.error(f"判断结果>>元素{locator}不存在")
            return False

    def is_selected(self,locator):
        # 判断下拉项是否被选择，返回bool值
        ele = self.findElement(locator)
        r = ele.is_selected()
        if r:
            self.logger.info(f"判断结果>>元素{locator}被选择")
        else:
            self.logger.error(f"判断结果>>元素{locator}未被选择")
            self.get_screen()
        return r

    def is_title(self,_title=''):
        try:
            result = WebDriverWait(self.driver,self.timeout,self.t).until(EC.title_is(_title))
            self.logger.info(f"判断结果>>网页标题为：{_title}")
            return result
        except:
            self.logger.error(f"判断结果>>网页标题不是：{_title}")
            self.get_screen()
            return False

    def is_title_contains(self,_title=''):
        try:
            result = WebDriverWait(self.driver,self.timeout,self.t).until(EC.title_contains(_title))
            self.logger.info(f"判断结果>>网页标题包含：{_title}")
            return result
        except:
            self.logger.error(f"判断结果>>网页标题不包含：{_title}")
            self.get_screen()
            return False

    def is_text_in_element(self,locator,_text=''):
        if not isinstance(locator,tuple):
            print('locator参数类型错误，必须传元祖类型：loc = ("id", "value")')
        try:
            result = WebDriverWait(self.driver,self.timeout,self.t).until(
                EC.text_to_be_present_in_element(locator,_text))
            self.logger.info(f"判断结果>>元素文本为：{_text}")
            return result
        except:
            self.logger.error(f"判断结果>>元素文本不为：{_text}")
            self.get_screen()
            return False

    def is_value_in_element(self,locator,_value=''):
        if not isinstance(locator,tuple):
            print('locator参数类型错误，必须传元祖类型：loc = ("id", "value")')
        try:
            result = WebDriverWait(self.driver,self.timeout,self.t).until(
                EC.text_to_be_present_in_element_value(locator,_value))
            self.logger.info(f"判断结果>>元素value值为：{_value}")
            return result
        except:
            self.logger.error(f"判断结果>>元素value值不为：{_value}")
            self.get_screen()
            return False

    def is_alert(self):
        try:
            result = WebDriverWait(self.driver,self.timeout,self.t).until(EC.alert_is_present())
            self.logger.info(f"判断结果>>存在alert，返回实例：{result}")
            return result
        except:
            self.logger.error("判断结果>>不存在alert")
            self.get_screen()
            return False

    def js_focus_element(self,locator):
        try:
            target = self.findElement(locator)
            self.driver.execute_script("arguments[0].scrollIntoView();",target)
            self.logger.info(f"聚焦元素：{str(locator)}")
            return True
        except:
            self.logger.error(f"聚焦元素{locator}失败")
            self.get_screen()
            return False

    def js_scroll_top(self):
        # 滚动到顶部
        try:
            js = "window.scrollTo(0,0)"
            self.driver.execute_script(js)
            self.logger.info("滚动到顶部成功")
            return True
        except:
            self.logger.error("滚动到顶部失败")
            self.get_screen()
            return False

    def js_scroll_end(self,x=0):
        # 滚动到底部
        try:
            js = "window.scrollTo(%s,document.body.scrollHeight)" % x
            self.driver.execute_script(js)
            self.logger.info("滚动到底部成功")
            return True
        except:
            self.logger.error("滚动到底部失败")
            self.get_screen()
            return False

    def select_by_index(self,locator,index=0):
        self.logger.info(f"根据下标：{index},查找下拉项")
        # 通过索引,index是索引第几个，从0开始，默认选第一个
        ele = self.findElement(locator)
        try:
            Select(ele).select_by_index(index)
            self.logger.info("成功定位到选项")
            return True
        except:
            self.logger.error("定位选项失败")
            self.get_screen()
            return False

    def select_by_value(self,locator,value):
        # 通过value属性
        self.logger.info(f"根据值：{value},查找下拉项")
        ele = self.findElement(locator)
        try:
            Select(ele).select_by_value(str(value))
            self.logger.info("成功定位到选项")
            return True
        except:
            self.logger.error("定位选项失败")
            self.get_screen()
            return False

    def select_by_text(self,locator,text):
        # 通过文本值定位
        self.logger.info(f"根据文本：{text},查找下拉选")
        ele = self.findElement(locator)
        try:
            Select(ele).select_by_visible_text(text)
            self.logger.info("成功定位到选项")
            return True
        except:
            self.logger.error("定位选项失败")
            self.get_screen()
            return False

    def switch_iframe(self,id_index_locator):
        # 切换iframe
        try:
            if isinstance(id_index_locator,int):
                self.logger.info(f"根据id：{id_index_locator}，切换iframe")
                self.driver.switch_to.frame(id_index_locator)
            elif isinstance(id_index_locator,str):
                self.logger.info(f"根据index：{id_index_locator}，切换iframe")
                self.driver.switch_to.frame(id_index_locator)
            elif isinstance(id_index_locator,tuple):
                self.logger.info(f"根据iframe实例：{id_index_locator}，切换iframe")
                ele = self.findElement(id_index_locator)
                self.driver.switch_to.frame(ele)
            self.logger.info("切换iframe成功")
            return True
        except:
            self.logger.error("切换iframe失败!!")
            self.get_screen()
            return False

    def switch_window(self,_window_num=''):
        try:
            handles = self.driver.window_handles
            self.driver.switch_to.window(handles[_window_num])
            self.logger.info("切换handler")
            return True
        except:
            self.logger.error("切换handle失败!!")
            self.get_screen()
            return False

    def switch_alert(self):
        self.logger.info("切换alert")
        r = self.is_alert()
        if not r:
            self.logger.error("alert不存在")
            self.get_screen()
        else:
            self.logger.info("alert存在")
        return r

    def move_to_element(self,locator):
        # 鼠标悬停操作
        ele = self.findElement(locator)
        try:
            ActionChains(self.driver).move_to_element(ele).perform()
            self.logger.info(f"鼠标悬停在元素：{str(locator)}")
            return True
        except:
            self.logger.error("悬停元素失败")
            self.get_screen()
            return False

    def get_screen(self,file_name=time.strftime('%Y-%m-%d %H-%M-%S',time.localtime(time.time()))):
        # 截图
        try:
            file_name = r"{}\{}.png".format(Conf.get_screen_path(),file_name)
            self.driver.get_screenshot_as_file(file_name)

            with open(file_name,'rb') as file:
                f = file.read()
                allure.attach(f,attachment_type=allure.attachment_type.PNG)

            self.logger.info("已成功截图，请确认！")
        except:
            raise Exception("截图失败!")

    def enter(self):
        # 键盘回车
        self.send_keys(Keys.ENTER)
        self.logger.info("回车")

    def screen(self):
        # 截屏
        self.get_screen()


def change_locator(locator):
    if locator[0] == 'css':
        locator = ('css selector',locator[1])
    elif locator[0] == 'cls':
        locator = ('class name',locator[1])
    elif locator[0] == 'tag':
        locator = ('tag name',locator[1])
    elif locator[0] == 'link':
        locator = ('link text',locator[1])
    return locator


def clear_folder(folder_path):
    # 遍历文件夹中的所有文件和子文件夹
    for root, dirs, files in os.walk(folder_path):
        # 删除文件
        for file in files:
            file_path = os.path.join(root, file)
            os.remove(file_path)
            # 删除子文件夹
        for subdir in dirs:
            dir_path = os.path.join(root, subdir)
            os.rmdir(dir_path)
