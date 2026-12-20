"""
整个项目中可以用的上下文用3个
page  用例中直接传page，默认使用登录后的context上下文创建的page对象
login_context  专门针对登录的用例创建的上下文，与其他环境隔离
admin_context  针对admin用户登录后的上下文环境
"""
from playwright.sync_api import BrowserContext, Page, expect
import pytest
import uuid
from pages.add_project_page import AddProjectPage
from pages.project_list_page import ProjectListPage


class TestMoreAccounts:

    @pytest.fixture(autouse=True)
    def start_for_each(self, login_first, page: Page, admin_context: BrowserContext):
        print("for each--start: 打开添加项目页")
        # 用户1
        self.user1_project = AddProjectPage(page)
        self.user1_project.navigate()
        # 用户2
        page2 = admin_context.new_page()
        self.user2_project = ProjectListPage(page2)
        self.user2_project.navigate()
        yield
        page2.close()
        print("for each--end: 后置操作")

    def test_delete_project(self):
        """
        测试流程：
        step--A账号登录，创建项目xxx
        step--B账号登录，删除项目xxx
        :return:
        """
        # 账号 1 添加项目
        test_project_name = str(uuid.uuid4()).replace('-', '')[:25]
        self.user1_project.fill_project_name(test_project_name)
        self.user1_project.fill_publish_app("xx")
        self.user1_project.fill_project_desc("xxx")
        # 断言跳转到项目列表页（使用 domcontentloaded 避免外部静态资源慢加载拖死 load 事件）
        with self.user1_project.page.expect_navigation(url="**/list_project.html", wait_until="domcontentloaded"):
            # 保存成功后，重定向到列表页
            self.user1_project.click_save_button()

        # 账号 2 操作删除（按请求方法精准等待 GET 搜索与 DELETE 删除响应，彻底消除硬等待与串包）
        self.user2_project.search_project(test_project_name)
        with self.user2_project.page.expect_response(
            lambda r: "/api/project" in r.url and r.request.method == "GET"
        ):
            self.user2_project.click_search_button()
        expect(self.user2_project.locator_table_tr.filter(has_text=test_project_name)).to_have_count(1)
        self.user2_project.delete_project(test_project_name)
        expect(self.user2_project.locator_boot_box_accept).to_be_visible()
        # 确定删除
        with self.user2_project.page.expect_response(
            lambda r: "/api/project/" in r.url and r.request.method == "DELETE"
        ) as resp:
            self.user2_project.locator_boot_box_accept.click()
        # 断言删除成功
        resp_obj = resp.value
        assert resp_obj.status == 200, f"删除失败 status={resp_obj.status}, body={resp_obj.text()}"
