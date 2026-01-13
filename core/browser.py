"""Playwright 浏览器自动化模块"""
import time
from typing import List
from playwright.sync_api import sync_playwright, Page, Browser
from core.models import Chapter


class TomatoPublisher:
    """番茄小说发布器"""
    
    # DOM 选择器集中管理
    SELECTORS = {
        'login_indicator': 'text=作品管理',  # 登录成功的标志
        'new_chapter_btn': 'text=新建章节',
        'chapter_title_input': 'input[placeholder*="章节标题"]',
        'chapter_content_textarea': 'textarea[placeholder*="章节内容"]',
        'scheduled_publish_radio': 'text=定时发布',
        'datetime_input': 'input[type="datetime-local"]',
        'publish_btn': 'button:has-text("发布")',
        'confirm_btn': 'button:has-text("确认")',
    }
    
    def __init__(self, headless: bool = False, slow_mo: int = 300):
        """
        初始化发布器
        
        Args:
            headless: 是否无头模式
            slow_mo: 操作延迟（毫秒）
        """
        self.headless = headless
        self.slow_mo = slow_mo
        self.playwright = None
        self.browser: Browser = None
        self.page: Page = None
    
    def start(self, url: str = "https://writer.tomatonovel.com/"):
        """
        启动浏览器并打开番茄作者后台
        
        Args:
            url: 番茄作者后台地址
        """
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            slow_mo=self.slow_mo
        )
        self.page = self.browser.new_page()
        self.page.goto(url)
        print(f"已打开番茄作者后台：{url}")
        print("正在等待登录...")
    
    def wait_for_login(self, timeout: int = 300000):
        """
        等待用户手动登录
        
        Args:
            timeout: 超时时间（毫秒），默认 5 分钟
        """
        print("请在浏览器中手动登录...")
        try:
            self.page.wait_for_selector(
                self.SELECTORS['login_indicator'],
                timeout=timeout
            )
            print("登录成功！")
            time.sleep(2)  # 等待页面稳定
        except Exception as e:
            print(f"等待登录超时或失败：{e}")
            print("请检查网络连接或重新登录")
            raise
    
    def publish_chapter(self, chapter: Chapter, wait_for_confirm: bool = True):
        """
        发布单个章节
        
        Args:
            chapter: 章节对象
            wait_for_confirm: 是否在发布前等待用户确认
        """
        print(f"\n开始发布第 {chapter.index} 章：{chapter.title}")
        
        try:
            # 1. 点击「新建章节」
            print("  → 点击新建章节...")
            self.page.click(self.SELECTORS['new_chapter_btn'])
            time.sleep(2)

            # 2. 填写章节标题
            print(f"  → 填写标题：{chapter.title}")
            self.page.fill(self.SELECTORS['chapter_title_input'], chapter.title)
            time.sleep(1)

            # 3. 填写章节正文
            print(f"  → 填写正文（{len(chapter.content)} 字符）...")
            self.page.fill(self.SELECTORS['chapter_content_textarea'], chapter.content)
            time.sleep(1)

            # 4. 选择定时发布
            if chapter.publish_time:
                print(f"  → 设置定时发布：{chapter.publish_time}")
                self.page.click(self.SELECTORS['scheduled_publish_radio'])
                time.sleep(1)

                # 5. 填写发布时间
                datetime_str = chapter.publish_time.strftime("%Y-%m-%dT%H:%M")
                self.page.fill(self.SELECTORS['datetime_input'], datetime_str)
                time.sleep(1)
            
            # 6. 等待用户确认
            if wait_for_confirm:
                print("\n⏸️  请在浏览器中检查章节内容，确认无误后按回车继续...")
                input("按回车键继续发布...")

            # 7. 点击发布按钮
            print("  → 点击发布...")
            self.page.click(self.SELECTORS['publish_btn'])
            time.sleep(2)

            # 8. 可能需要二次确认
            try:
                self.page.click(self.SELECTORS['confirm_btn'], timeout=3000)
                time.sleep(1)
            except:
                pass  # 没有确认按钮，忽略
            
            print(f"✅ 第 {chapter.index} 章发布成功！")

        except Exception as e:
            print(f"❌ 第 {chapter.index} 章发布失败：{e}")
            print("请检查网络连接或页面是否正常")
            raise
    
    def publish_all(self, chapters: List[Chapter], wait_for_confirm: bool = True):
        """
        发布所有章节
        
        Args:
            chapters: 章节列表
            wait_for_confirm: 是否在每章发布前等待用户确认
        """
        total = len(chapters)
        print(f"\n开始批量发布，共 {total} 章")
        
        for i, chapter in enumerate(chapters, 1):
            print(f"\n进度：{i}/{total}")
            try:
                self.publish_chapter(chapter, wait_for_confirm)
            except Exception as e:
                print(f"发布过程中出错，已停止。错误：{e}")
                print(f"已成功发布 {i-1} 章")
                break

            # 章节间延迟
            if i < total:
                print("  → 等待 3 秒后继续下一章...")
                time.sleep(3)

        print(f"\n🎉 全部完成！成功发布 {total} 章")
    
    def close(self):
        """关闭浏览器"""
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
        print("浏览器已关闭")
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
