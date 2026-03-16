# -*- coding: utf-8 -*-
import tkinter as tk
import requests
import json

class BaiduTranslateGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("百度翻译")
        self.root.geometry("500x400")
        
        # 创建输入框
        self.input_label = tk.Label(root, text="请输入要翻译的内容:")
        self.input_label.pack(pady=10)
        
        self.input_entry = tk.Entry(root, width=50, font=("Arial", 12))
        self.input_entry.pack(pady=5)
        # 绑定回车键触发翻译
        self.input_entry.bind("<Return>", self.translate)
        
        # 创建翻译按钮
        self.translate_button = tk.Button(root, text="翻译", command=self.translate, font=("Arial", 12))
        self.translate_button.pack(pady=10)
        
        # 创建结果显示区域
        self.result_label = tk.Label(root, text="翻译结果:")
        self.result_label.pack(pady=10)
        
        self.result_text = tk.Text(root, width=60, height=15, font=("Arial", 10))
        self.result_text.pack(pady=5)
        
    def translate(self, event=None):
        # 获取输入内容
        sug = self.input_entry.get().strip()
        if not sug:
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, "请输入要翻译的内容")
            return
        
        # 清空结果区域
        self.result_text.delete(1.0, tk.END)
        
        # 发送请求
        post_url = 'https://fanyi.baidu.com/sug'
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
        }
        data = {
            'kw': sug
        }
        
        try:
            response = requests.post(post_url, data=data, headers=headers)
            # 获取响应数据
            dic_obj = response.json()
            
            # 解析并展示翻译结果
            self.result_text.insert(tk.END, f'翻译内容: {sug}\n')
            self.result_text.insert(tk.END, '\n翻译结果:\n')
            self.result_text.insert(tk.END, '-' * 50 + '\n')
            
            if dic_obj.get('errno') == 0 and 'data' in dic_obj:
                data_list = dic_obj['data']
                if data_list:
                    for i, item in enumerate(data_list, 1):
                        keyword = item.get('k', '')
                        translation = item.get('v', '')
                        self.result_text.insert(tk.END, f'[{i}] {keyword}:\n')
                        self.result_text.insert(tk.END, f'  {translation}\n')
                        self.result_text.insert(tk.END, '-' * 50 + '\n')
                else:
                    self.result_text.insert(tk.END, '未找到翻译结果\n')
            else:
                self.result_text.insert(tk.END, '翻译失败，请稍后重试\n')
        except Exception as e:
            self.result_text.insert(tk.END, f'错误: {str(e)}\n')

if __name__ == '__main__':
    root = tk.Tk()
    app = BaiduTranslateGUI(root)
    root.mainloop()