# coding=utf-8
import logging.config
import os
import yaml
import datetime
from config import Conf


class Logger:

    def __init__(self,logger=None):
        self.logger = logging.getLogger(logger)
        default_level = logging.DEBUG
        logs_path = Conf.get_logs_path()
        logs_yaml = os.path.join(Conf.get_config_path(), "logging.yaml")

        if os.path.exists(logs_yaml):
            with open(logs_yaml,'rt',encoding="utf-8") as f:
                config = yaml.load(f,Loader=yaml.SafeLoader)
            # log文件路径
            current_time = datetime.datetime.now()
            log_file = current_time.strftime("%Y-%m-%d")
            config['handlers']['info_file_handler']['filename'] = f'{logs_path}\\{log_file}.log'
            config['handlers']['error_file_handler']['filename'] = f'{logs_path}\\errors.log'
            logging.config.dictConfig(config)
        else:
            logging.basicConfig(level=default_level)
            print("该yaml日志配置文件不存在,请检查路径")

    def getLogger(self):
        return self.logger
