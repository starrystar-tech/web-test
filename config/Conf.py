import os

# 获取当前项目的绝对路径
current = os.path.abspath(__file__)
BASE_DIR = os.path.dirname(os.path.dirname(current))

# 定义目录路径
_config_path = os.path.join(BASE_DIR, "config")
_data_path = os.path.join(BASE_DIR, "data")
_testcase_path = os.path.join(BASE_DIR, "testcase")
_reports_path = os.path.join(BASE_DIR, "reports")
_screen_path = os.path.join(BASE_DIR, "screen")
_logs_path = os.path.join(BASE_DIR, "logs")


def get_project_path():
    return BASE_DIR


def get_config_path():
    return _config_path


def get_data_path():
    return _data_path


def get_testcase_path():
    return _testcase_path


def get_report_path():
    return _reports_path


def get_screen_path():
    return _screen_path


def get_logs_path():
    return _logs_path


def get_retry():
    return 0


