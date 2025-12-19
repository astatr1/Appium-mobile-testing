from framework.elements.base_element import BaseElement


class Label(BaseElement):
    def __init__(self, locator, name):
        self.__locator = locator
        self.__name = name
        super().__init__(locator, name)
