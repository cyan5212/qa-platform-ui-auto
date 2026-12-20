import os
import pytest

if __name__ == '__main__':
    # 运行测试用例（每次运行先清理旧的 Allure 原始结果目录，避免历史失败结果残留）
    pytest.main(['--alluredir', './reports', '--clean-alluredir'])
    # 生成测试报告
    os.system('allure generate ./reports -o ./allure_report --clean')
    # 打开测试报告
    # os.system('allure serve ./reports')
