# Skill: 网页自动化登录

## 用途
通过 Playwright 实现网页自动化登录，支持二维码扫码登录流程。

## 核心经验

### 1. 知识星球登录流程
```
访问 https://wx.zsxq.com/
    ↓
点击"获取登录二维码"按钮
    ↓
点击弹窗"同意"按钮
    ↓
等待二维码生成（5秒）
    ↓
用户扫码
    ↓
页面跳转到 /groups（登录成功）
```

### 2. 关键技巧
- **不要尝试点击复选框**：知识星球的协议勾选不是标准 checkbox，直接点击"获取登录二维码"按钮会触发弹窗
- **使用持久化浏览器上下文**：`launch_persistent_context()` 可以保存登录状态，避免重复扫码
- **等待时间要足够**：二维码生成需要 3-5 秒，登录跳转可能需要更长时间

### 3. 代码模板
```python
from playwright.sync_api import sync_playwright
import time

USER_DATA_DIR = "/path/to/browser/data"

def login():
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            USER_DATA_DIR,
            headless=True,
            viewport={"width": 1280, "height": 800}
        )
        page = context.new_page()
        
        # 检查是否已登录
        page.goto("https://wx.zsxq.com/groups")
        time.sleep(3)
        
        if "/group" in page.url:
            print("已登录")
            return context, page
        
        # 未登录，执行登录流程
        page.goto("https://wx.zsxq.com/")
        time.sleep(2)
        
        page.click("text=获取登录二维码")
        time.sleep(2)
        page.click("button:has-text('同意')")
        time.sleep(5)
        
        page.screenshot(path="qr.png")
        print("请扫码")
        
        # 等待登录
        for i in range(180):
            time.sleep(1)
            if "/group" in page.url:
                print("登录成功")
                return context, page
        
        raise TimeoutError("登录超时")
```

## 注意事项
1. 服务器环境可能限制进程运行时间，本地运行更稳定
2. 二维码有效期约 5 分钟，过期需要重新生成
3. 持久化数据保存在 USER_DATA_DIR 目录中
