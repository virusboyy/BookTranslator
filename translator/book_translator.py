from typing import Optional

from ai_models.model import Model
from translator.file_writer import FileWriter
from translator.pdf_parser import parse_pdf
from utils.log_utils import log


class PDFTranslator:
    """
    翻译一个pdf文件的书籍
    """
    def __init__(self, model: Model):
        self.book = None
        self.model = model
        self.writer = FileWriter(self.book)

    def translate_book(self, file_path: str, out_file_format: str = 'PDF', target_language: str = '中文',
                       out_file_path: str = None, pages: Optional[int] = None) :
        """
        翻译一本书
        :param file_path:
        :param out_file_format:
        :param target_language:
        :param out_file_path:
        :param pages:
        :return:
        """
        # 解析这个pdf文件
        self.book = parse_pdf(file_path, pages)

        self.writer.book = self.book
        # 遍历所有页
        for page_index, page in enumerate(self.book.pages):
            for content_index, content in enumerate(page.contents):
                # 开始翻译每一个内容
                # 得到翻译的提示词文本
                prompt = self.model.make_prompt(content, target_language)
                log.debug(f'传给大语言模型的提示词为：{prompt}')
                translation_text, status = self.model.request_model(prompt)
                log.debug(f'翻译是否成功的状态为：\n{status}。\n翻译之后的内容为：\n{translation_text}')
                # 将翻译之后的文本和状态设置到content对象中（保存）
                self.book.pages[page_index].contents[content_index].set_translation(translation_text, status)

        # 把翻译之后的所有数据，写入文件
        self.writer.save_book(out_file_path, out_file_format)

