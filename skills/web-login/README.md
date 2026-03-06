# 网页自动化登录工具包

## 安装依赖
```bash
pip install playwright
playwright install chromium
```

## 快速开始

### 知识星球登录
```python
from web_login import ZsxqLogin

# 创建登录实例
login = ZsxqLogin("./my_data")

# 执行登录（会自动生成二维码、等待扫码）
if login.login():
    print("登录成功！")
    # 获取页面进行操作
    page = login.page
    page.goto("https://wx.zsxq.com/groups")
else:
    print("登录失败")

# 关闭浏览器
login.close()
```

### 通用网页登录
```python
from web_login import WebLoginManager

# 创建管理器
manager = WebLoginManager("./browser_data")
manager.start()

# 生成二维码
manager.generate_qr_code(
    url="https://example.com/login",
    qr_selector="#get-qr-btn",
    agree_selector="#agree-btn",
    screenshot_path="qr.png"
)

# 等待登录
if manager.wait_for_login(url_contains="/dashboard"):
    print("登录成功")

manager.close()
```

## 特点
- 自动保存登录状态（使用持久化浏览器上下文）
- 支持二维码登录流程
- 可复用的通用登录框架
