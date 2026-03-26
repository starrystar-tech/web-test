import openpyxl
import os
from pathlib import Path
from common import logger
from config import Conf


class ExcelUtil:
    def __init__(self):
        self.logger = logger.Logger().getLogger()
        # self.xlsx_files = [path for path in Path('../data/').rglob('*.xlsx')]
        self.dirname = Conf.get_data_path()
        self.desktop_path = os.path.join(os.path.expanduser('~'),'Desktop')  # 桌面路径

    def read_excel(self,filename):
        xlsx_files = [path for path in Path(self.dirname).rglob(filename + '.xlsx')]
        if len(xlsx_files) < 1:
            self.logger.error(f"文件<{filename + '.xlsx'}>未找到")
            raise

        try:
            wbs = [openpyxl.load_workbook(wb,data_only=True) for wb in xlsx_files]
        except:
            self.logger.error(f"读取 {xlsx_files[0]} 失败")
            raise Exception("读取文件失败")

        for wb in wbs:
            sheets = wb.worksheets
            sheet_list = []
            # 遍历每个sheet
            for index,sheet in enumerate(sheets):
                # 检查工作表是否可见，过滤已隐藏sheet
                if sheet.sheet_state != 'visible': continue

                sheet_dict = {'file_name': filename,'sheet_name': wb.sheetnames[index]}
                content_dict = []

                # 遍历sheet内容
                for line,row in enumerate(sheet.iter_rows()):
                    # 过滤首行和空行
                    if all(cell.value is None for cell in row) or line == 0:
                        continue
                    row_list = []
                    for cell in row:
                        row_list.append(cell.value)
                    content_dict.append(row_list)
                sheet_dict['data'] = content_dict
                # 过滤空sheet
                if len(sheet_dict['data']) > 0:
                    sheet_list.append(sheet_dict)
            # print(sheet_list)
            wb.close()
            return sheet_list

    def write_excel(self,filename,excel_datas):
        xlsx_files = [path for path in Path(self.desktop_path).rglob(filename + '.xlsx')]
        file_path = f"{self.desktop_path}\\{filename}.xlsx"

        # 文件不存在则创建
        if len(xlsx_files) < 1:
            openpyxl.Workbook().save(file_path)

        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook.active

        # 清空excel内容再写入
        sheet.delete_rows(1,sheet.max_row)
        for row in excel_datas:
            sheet.append(row)
        workbook.save(file_path)


if __name__ == "__main__":
    base = ExcelUtil()
    # base.read_excel('template')
    excel_data = [['类型','名称','状态'],['a1','b2','c3']]
    # base.write_excel('工作中转站',excel_data)
