import allure
from playwright.sync_api import Page


class AddProjectPage:

    def __init__(self, page: Page):
        self.page = page
        self.locator_project_name = page.get_by_label("项目名称:")
        self.locator_publish_app = page.get_by_label("所属应用:")
        self.locator_project_desc = page.get_by_label('项目描述:')
        self.locator_save_button = page.get_by_text('点击提交')
        self.locator_boot_box = page.locator('.bootbox-body')

    def navigate(self):
        with allure.step("导航到新增项目页 /add_project.html"):
            self.page.goto("/add_project.html")

    def fill_project_name(self, name):
        with allure.step(f"输入项目名称：{name}"):
            self.locator_project_name.fill(name)

    def fill_publish_app(self, text):
        with allure.step(f"输入所属应用：{text}"):
            self.locator_publish_app.fill(text)

    def fill_project_desc(self, text):
        with allure.step(f"输入项目描述：{text}"):
            self.locator_project_desc.fill(text)

    def click_save_button(self):
        with allure.step("点击「点击提交」保存项目"):
            self.locator_save_button.click()

    def input_project(self, name: str, app: str, desc: str) -> None:
        """
        新增项目
        :param name: 项目名称
        :param app: 发布app
        :param desc: 描述
        :return: None
        """
        with allure.step(f"填写完整项目信息：{name}"):
            self.locator_project_name.fill(name)
            self.locator_publish_app.fill(app)
            self.locator_project_desc.fill(desc)
