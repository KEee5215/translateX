# -*- coding: utf-8 -*-
import sys
import threading
import time
import requests
import json
from pystray import Icon, Menu, MenuItem
from PIL import Image, ImageDraw
import tkinter as tk
from tkinter import ttk

class FloatingTranslator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()  # 初始隐藏主窗口
        self.create_icon()
        self.create_interface()
        self.hover_timer = None
        self.is_hovered = False
        self.is_translating = False
    
    def create_icon(self):
        # 创建一个简单的图标
        image = Image.new('RGB', (64, 64), color=(73, 109, 137))
        draw = ImageDraw.Draw(image)
        draw.text((10, 20), '翻', fill=(255, 255, 255), font_size=30)
        
        # 创建系统托盘图标
        self.icon = Icon('百度翻译', image, '百度翻译', 
                      Menu(
                          MenuItem('显示', self.show_interface),
                          MenuItem('退出', self.exit_app)
                      ))
        
        # 启动托盘图标
        threading.Thread(target=self.icon.run, daemon=True).start()
    
    def create_interface(self):
        # 创建浮动窗口
        self.window = tk.Toplevel(self.root)
        self.window.title('百度翻译')
        self.window.geometry('450x200')
        self.window.overrideredirect(True)  # 无标题栏
        self.window.attributes('-topmost', True)  # 置顶
        self.window.attributes('-alpha', 0.95)  # 半透明
        
        # 设置窗口样式
        style = ttk.Style()
        style.configure('TButton', font=('微软雅黑', 10))
        style.configure('TEntry', font=('微软雅黑', 10))
        style.configure('TLabel', font=('微软雅黑', 10))
        
        # 创建主框架
        main_frame = ttk.Frame(self.window, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 输入区域
        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.input_var = tk.StringVar()
        self.input_entry = ttk.Entry(input_frame, textvariable=self.input_var, font=('微软雅黑', 10))
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.input_entry.bind('<Return>', lambda e: self.translate())
        
        self.translate_btn = ttk.Button(input_frame, text='翻译', command=self.translate)
        self.translate_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        # 结果区域
        self.result_var = tk.StringVar(value='翻译结果将显示在这里')
        self.result_label = ttk.Label(main_frame, textvariable=self.result_var, 
                                    font=('微软雅黑', 10), wraplength=400, 
                                    justify=tk.LEFT, relief=tk.SUNKEN, padding=10)
        self.result_label.pack(fill=tk.BOTH, expand=True)
        
        # 初始隐藏
        self.window.withdraw()
        
        # 绑定鼠标事件
        self.window.bind('<Enter>', self.on_enter)
        self.window.bind('<Leave>', self.on_leave)
        self.window.bind('<Button-1>', self.start_drag)
        self.window.bind('<B1-Motion>', self.drag_window)
    
    def show_interface(self):
        # 显示界面
        self.window.deiconify()
        self.window.lift()
        self.input_entry.focus()
    
    def hide_interface(self):
        # 隐藏界面
        if not self.is_translating:
            self.window.withdraw()
    
    def on_enter(self, event):
        # 鼠标进入事件
        self.is_hovered = True
    
    def on_leave(self, event):
        # 鼠标离开事件
        self.is_hovered = False
        # 延迟隐藏，以便用户有时间点击
        threading.Thread(target=self.delayed_hide).start()
    
    def delayed_hide(self):
        time.sleep(1)  # 1秒后隐藏
        if not self.is_hovered and not self.is_translating:
            self.root.after(0, self.hide_interface)
    
    def start_drag(self, event):
        # 开始拖动
        self.x = event.x
        self.y = event.y
    
    def drag_window(self, event):
        # 拖动窗口
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.window.winfo_x() + deltax
        y = self.window.winfo_y() + deltay
        self.window.geometry(f'+{x}+{y}')
    
    def translate(self):
        # 翻译功能
        text = self.input_var.get().strip()
        if not text:
            self.result_var.set('请输入要翻译的内容')
            return
        
        # 显示加载状态
        self.is_translating = True
        self.result_var.set('正在翻译...')
        
        # 使用线程处理网络请求，避免阻塞主线程
        threading.Thread(target=self.translate_worker, args=(text,), daemon=True).start()
    
    def translate_worker(self, text):
        try:
            post_url = 'https://fanyi.baidu.com/sug'
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
            }
            data = {'kw': text}
            response = requests.post(post_url, data=data, headers=headers, timeout=5)
            result = response.json()
            
            # 解析翻译结果
            if 'errno' in result and result['errno'] == 0:
                if 'data' in result:
                    translations = []
                    for item in result['data']:
                        if 'v' in item:
                            translations.append(item['v'])
                    if translations:
                        self.root.after(0, lambda: self.result_var.set('\n'.join(translations)))
                    else:
                        self.root.after(0, lambda: self.result_var.set('未找到翻译结果'))
                else:
                    self.root.after(0, lambda: self.result_var.set('未找到翻译结果'))
            else:
                self.root.after(0, lambda: self.result_var.set('翻译失败，请稍后重试'))
        except requests.exceptions.Timeout:
            self.root.after(0, lambda: self.result_var.set('网络连接超时，请检查网络连接'))
        except requests.exceptions.ConnectionError:
            self.root.after(0, lambda: self.result_var.set('网络连接失败，请检查网络连接'))
        except Exception as e:
            self.root.after(0, lambda: self.result_var.set(f'错误: {str(e)}'))
        finally:
            # 翻译完成，重置状态
            self.is_translating = False
    
    def exit_app(self):
        # 退出应用
        self.icon.stop()
        self.root.quit()
    
    def run(self):
        # 运行应用
        self.root.mainloop()

if __name__ == '__main__':
    translator = FloatingTranslator()
    translator.run()
