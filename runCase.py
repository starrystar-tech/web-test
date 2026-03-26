import pytest
import os
from common import driverUtil
from config import Conf


if __name__ == '__main__':
    # allure命令
    retry = Conf.get_retry()  # 重跑次数
    command = ["--clean-alluredir","-vs","--reruns",str(retry),"--alluredir","./reports/xml"]

    # 清空截图文件夹
    folder_path = Conf.get_screen_path()
    driverUtil.clear_folder(folder_path)

    # 执行pytest和allure命令
    pytest.main(command)
    os.system("allure generate --clean reports/xml -o  reports/html")

