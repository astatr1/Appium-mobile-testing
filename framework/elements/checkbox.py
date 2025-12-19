from framework.elements.base_element import BaseElement


class Checkbox(BaseElement):
    def __init__(self, locator, name):
        self.__locator = locator
        self.__name = name
        super().__init__(locator, name)

    def select(self):
        if not self.is_selected():
            self.click()

    def unselect(self):
        if self.is_selected():
            self.click()

    def is_selected(self):
        return self.scroll_to_element().is_selected()
