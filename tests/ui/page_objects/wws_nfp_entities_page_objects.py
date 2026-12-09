import re

class WWS_Not_For_Profit_Entities:
    PAGE_PATH = "/who-we-serve/not-for-profit-entities"


    def __init__(self, page: Page, base_url: str):
        self.page = page

