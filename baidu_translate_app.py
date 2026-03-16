# -*- coding: utf-8 -*-
import requests
import json
import tkinter as tk
from tkinter import ttk
import threading
import time

class BaiduTranslateApp:
    def __init__(self, root):
        self.root = root
        self.root.title("百度翻译")
        self.root.geometry("500x400")
        self.root.resizable(True, True)
        
        # 创建主框架
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 输入区域
        self.input_frame = ttk.LabelFrame(self.main_frame, text="输入", padding="10")
        self.input_frame.pack(fill=tk.X, pady=5)
        
        self.input_text = tk.Text(self.input_frame, height=5, wrap=tk.WORD)
        self.input_text.pack(fill=tk.X, pady=5)
        
        # 按钮区域
        self.button_frame = ttk.Frame(self.main_frame)
        self.button_frame.pack(fill=tk.X, pady=5)
        
        self.translate_button = ttk.Button(self.button_frame, text="翻译", command=self.translate)
        self.translate_button.pack(side=tk.LEFT, padx=5)
        
        self.clear_button = ttk.Button(self.button_frame, text="清空", command=self.clear)
        self.clear_button.pack(side=tk.LEFT, padx=5)
        
        # 状态标签
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        self.status_label = ttk.Label(self.button_frame, textvariable=self.status_var)
        self.status_label.pack(side=tk.RIGHT, padx=5)
        
        # 输出区域
        self.output_frame = ttk.LabelFrame(self.main_frame, text="翻译结果", padding="10")
        self.output_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.output_text = tk.Text(self.output_frame, height=10, wrap=tk.WORD, state=tk.DISABLED)
        self.output_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
    def translate(self):
        # 获取输入内容
        input_content = self.input_text.get(1.0, tk.END).strip()
        if not input_content:
            self.status_var.set("请输入要翻译的内容")
            return
        
        # 禁用按钮，防止重复点击
        self.translate_button.config(state=tk.DISABLED)
        self.status_var.set("翻译中...")
        
        # 启动异步线程进行翻译
        thread = threading.Thread(target=self.translate_async, args=(input_content,))
        thread.daemon = True
        thread.start()
    
    def translate_async(self, input_content):
        start_time = time.time()
        try:
            # 百度翻译API请求
            post_url = 'https://fanyi.baidu.com/sug'
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
            }
            data = {
                'kw': input_content
            }
            
            # 设置3秒超时
            response = requests.post(post_url, data=data, headers=headers, timeout=3)
            
            # 检查响应时间
            elapsed_time = time.time() - start_time
            if elapsed_time > 3:
                self.safe_update_status(f"警告：响应时间过长 ({elapsed_time:.2f}秒)")
            
            # 解析响应
            dic_obj = response.json()
            
            # 格式化输出结果
            result = self.format_result(dic_obj)
            self.safe_update_output(result)
            self.safe_update_status(f"翻译成功 (耗时: {elapsed_time:.2f}秒)")
            
        except requests.exceptions.Timeout:
            self.safe_update_status("错误：请求超时，请稍后重试")
            self.safe_update_output("翻译失败：请求超时")
        except requests.exceptions.RequestException as e:
            self.safe_update_status(f"错误：网络请求失败: {str(e)}")
            self.safe_update_output(f"翻译失败：{str(e)}")
        except Exception as e:
            self.safe_update_status(f"错误：{str(e)}")
            self.safe_update_output(f"翻译失败：{str(e)}")
        finally:
            # 重新启用按钮
            self.safe_enable_button()
    
    def safe_update_output(self, text):
        """安全更新输出文本"""
        try:
            self.root.after(0, self.update_output, text)
        except RuntimeError:
            # 主循环不在运行时，直接更新
            self.update_output(text)
    
    def safe_update_status(self, text):
        """安全更新状态标签"""
        try:
            self.root.after(0, self.update_status, text)
        except RuntimeError:
            # 主循环不在运行时，直接更新
            self.update_status(text)
    
    def safe_enable_button(self):
        """安全启用翻译按钮"""
        try:
            self.root.after(0, self.enable_button)
        except RuntimeError:
            # 主循环不在运行时，直接更新
            self.enable_button()
    
    def format_result(self, dic_obj):
        """格式化翻译结果"""
        if 'data' in dic_obj:
            result = []
            for item in dic_obj['data']:
                if 'k' in item and 'v' in item:
                    result.append(f"{item['k']}: {item['v']}")
            if result:
                return '\n'.join(result)
            else:
                return "未找到翻译结果"
        else:
            return "无效的响应数据"
    
    def update_output(self, text):
        """更新输出文本"""
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, text)
        self.output_text.config(state=tk.DISABLED)
    
    def update_status(self, text):
        """更新状态标签"""
        self.status_var.set(text)
    
    def enable_button(self):
        """启用翻译按钮"""
        self.translate_button.config(state=tk.NORMAL)
    
    def clear(self):
        """清空输入和输出"""
        self.input_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.DISABLED)
        self.status_var.set("就绪")

if __name__ == '__main__':
    root = tk.Tk()
    app = BaiduTranslateApp(root)
    root.mainloop()