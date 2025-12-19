from framework.elements.base_element import BaseElement


class Button(BaseElement):
    def __init__(self, locator, name):
        self.__locator = locator
        self.__name = name
        super().__init__(locator, name)

    def scroll_and_click(self):
        self.scroll_to_element().click()
