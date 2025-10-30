from book.page import Page


class Book:
    """
    代表需要翻译的一本书
    """
    def __init__(self, file_path):
        self.file_path = file_path
        self.pages = [] # 这本书中的所有页

    def add_page(self, page: Page):
        self.pages.append(page)