# 研发测试管理平台 Web UI 自动化测试框架 (qa-platform-ui-auto)

基于 `Python + Pytest + Playwright + POM + Allure` 构建的企业研发测试资产管理后台 Web UI 自动化回归测试工程，覆盖 **7 大核心模块、57 条端到端与前端容错用例**。

## 核心架构特性
- **POM 页面对象分层 (`pages/`)**：6 个核心业务页面（登录、注册、新增项目、项目列表、新增模块、环境管理）定位器与交互动作独立封装，零业务断言耦合。
- **三态会话级 `BrowserContext` 隔离 (`plugins/` + `cases/conftest.py`)**：二次定制本地 `pytest-playwright` 插件，默认 `context` 升级为 `session` 级实现 36 条单角色业务用例（含跨角色员工侧共 37 条）全局单次登录复用；同时开辟 `unlogin_context` 隔离登录/注册页、开辟 `admin_context` 实现普通成员建项与管理员跨角色删项同台验证。
- **浏览器网络层异常 Mock (`mocks/mock_api.py`)**：基于 `page.route` 集中拦截并模拟 `400` 重名、`403` 越权删除、`500` 服务端崩溃及空列表边界，零后端侵入、零脏数据验证前端弹窗容错。
- **失败现场全自动留证 (`plugins/pytest_playwright.py` + `conftest.py`)**：通过 Pytest Hook 自动提取类与函数中文注释生成 Allure 模块与用例标题，失败时自动将网页截图 (`.png`)、操作录屏 (`.webm`) 双证挂载至 Allure 报告（`--tracing` 启停已预配，按用例落盘 `trace.zip` 作为后续完善项）。

## 快速运行
```powershell
# 1. 安装依赖与浏览器内核
pip install -r requirements.txt
playwright install chromium

# 2. 查看全部 57 条用例采集列表
pytest --collect-only -q

# 3. 快速运行登录模块 10 条用例
pytest cases/test_login.py -v

# 4. 全量运行 57 条用例并生成 Allure 报告
python run.py
```
