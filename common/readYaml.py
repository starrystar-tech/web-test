import yaml
import os
from config import Conf


def read(yaml_name=None):
    # 获取当前脚本所在文件夹路径
    config_path = Conf.get_config_path()
    # 获取yaml文件路径
    yamlPath = os.path.join(config_path, yaml_name)
    # open方法打开直接读出来
    f = open(yamlPath,'r',encoding='utf-8')
    cfg = f.read()
    d = yaml.load(cfg,Loader=yaml.SafeLoader)  # 用load方法转字典
    return d


# 单个文档的读取
def data(yamlf):
    with open(yamlf,'rb') as f:
        _data = yaml.safe_load(f)
    return _data


# 多个文档的读取
def data_all(yamlf):
    with open(yamlf,'rb') as f:
        _data_all = list(yaml.safe_load_all(f))
    return _data_all
