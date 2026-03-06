#!/usr/bin/env python3
"""
网页自动化登录工具包
支持二维码登录、持久化会话管理
"""

import os
import time
from typing import Optional, Tuple

class WebLoginManager:
    """网页登录管理器"""
    
    def __init__(self, user_data_dir: str):
        """
        初始化登录管理器
        :param user_data_dir: 浏览器数据保存目录
        """
        self.user_data_dir = user_data_dir
        os.makedirs(user_data_dir, exist_ok=True)
        self.context = None
        self.page = None
    
    def start(self, headless: bool = True) -> bool:
        """
        启动浏览器
        :param headless: 是否无头模式
        :return: 是否成功
        """
        try:
            from playwright.sync_api import sync_playwright
            
            self._playwright = sync_playwright().start()
            self.context = self._playwright.chromium.launch_persistent_context(
                self.user_data_dir,
                headless=headless,
                viewport={"width": 1280, "height": 800}
            )
            self.page = self.context.new_page()
            return True
        except Exception as e:
            print(f"启动浏览器失败: {e}")
            return False
    
    def is_logged_in(self, url_contains: str = "/group") -> bool:
        """
        检查是否已登录
        :param url_contains: 登录后 URL 包含的特征字符串
        :return: 是否已登录
        """
        if not self.page:
            return False
        return url_contains in self.page.url
    
    def generate_qr_code(self, url: str, qr_selector: str, 
                         agree_selector: str, screenshot_path: str = "qr.png") -> bool:
        """
        生成二维码
        :param url: 登录页面 URL
        :param qr_selector: 获取二维码按钮的选择器
        :param agree_selector: 同意按钮选择器
        :param screenshot_path: 二维码截图保存路径
        :return: 是否成功
        """
        try:
            self.page.goto(url)
            time.sleep(2)
            
            # 点击获取二维码
            self.page.click(qr_selector)
            time.sleep(2)
            
            # 点击同意
            self.page.click(agree_selector)
            time.sleep(5)
            
            # 截图
            self.page.screenshot(path=screenshot_path)
            return True
        except Exception as e:
            print(f"生成二维码失败: {e}")
            return False
    
    def wait_for_login(self, url_contains: str = "/group", timeout: int = 180) -> bool:
        """
        等待扫码登录
        :param url_contains: 登录成功 URL 特征
        :param timeout: 超时时间（秒）
        :return: 是否登录成功
        """
        print(f"⏳ 等待登录（最多{timeout}秒）...")
        for i in range(timeout):
            time.sleep(1)
            if url_contains in self.page.url:
                print("✅ 登录成功！")
                return True
            if i % 10 == 0:
                print(f"  等待中... {i}s")
        print("⏱️ 登录超时")
        return False
    
    def close(self):
        """关闭浏览器"""
        if self.context:
            self.context.close()
        if hasattr(self, '_playwright'):
            self._playwright.stop()


class ZsxqLogin(WebLoginManager):
    """知识星球专用登录类"""
    
    def __init__(self, user_data_dir: str = "./zsxq_data"):
        super().__init__(user_data_dir)
    
    def login(self) -> bool:
        """执行知识星球登录流程"""
        if not self.start():
            return False
        
        # 检查是否已登录
        self.page.goto("https://wx.zsxq.com/groups")
        time.sleep(3)
        
        if self.is_logged_in():
            print("✅ 已登录")
            return True
        
        # 生成二维码
        print("📝 生成二维码...")
        if self.generate_qr_code(
            url="https://wx.zsxq.com/",
            qr_selector="text=获取登录二维码",
            agree_selector="button:has-text('同意')",
            screenshot_path="zsxq_qr.png"
        ):
            print("✅ 二维码已保存到 zsxq_qr.png，请扫码")
            return self.wait_for_login()
        
        return False


if __name__ == "__main__":
    # 使用示例
    login = ZsxqLogin("./my_zsxq_data")
    if login.login():
        print("登录成功，可以开始操作页面")
        # 在这里添加你的操作代码
        # login.page.goto("...")
    else:
        print("登录失败")
    login.close()
