import allure
from playwright.sync_api import Page


class AddModulePage:

    def __init__(self, page: Page):
        self.page = page
        self.locator_module_name = page.get_by_label("模块名称:")
        self.locator_module_project = page.get_by_label("所属项目:")
        self.locator_module_desc = page.get_by_label('模块描述:')
        self.locator_save_button = page.get_by_text('点击提交')
        # boot box
        self.locator_boot_box = page.locator('.bootbox-body')

    def navigate(self):
        with allure.step("导航到新增模块页 /add_module.html"):
            self.page.goto("/add_module.html")

    def fill_module_name(self, name):
        with allure.step(f"输入模块名称：{name}"):
            self.locator_module_name.fill(name)

    def select_module_by_value(self, value):
        with allure.step(f"下拉选择所属项目：{value}"):
            self.locator_module_project.select_option(value=value)

    def fill_module_desc(self, desc):
        with allure.step(f"输入模块描述：{desc}"):
            self.locator_module_desc.fill(desc)

    def click_save_module(self):
        with allure.step("点击「点击提交」保存模块"):
            self.locator_save_button.click()
