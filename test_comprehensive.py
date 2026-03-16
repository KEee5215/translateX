# -*- coding: utf-8 -*-
"""
全面测试百度翻译应用
"""
import unittest
import requests
from unittest.mock import patch, MagicMock
import tkinter as tk
import time
from baidu_translate_app import BaiduTranslateApp

class TestComprehensiveTranslateApp(unittest.TestCase):
    """全面测试百度翻译应用"""
    
    def setUp(self):
        """设置测试环境"""
        self.root = tk.Tk()
        self.app = BaiduTranslateApp(self.root)
        self.root.withdraw()  # 隐藏窗口
    
    def tearDown(self):
        """清理测试环境"""
        self.root.destroy()
    
    def test_clear_functionality(self):
        """测试清空功能"""
        # 输入一些内容
        test_input = "Hello world"
        self.app.input_text.insert(tk.END, test_input)
        
        # 模拟输出内容
        self.app.output_text.config(state=tk.NORMAL)
        self.app.output_text.insert(tk.END, "你好世界")
        self.app.output_text.config(state=tk.DISABLED)
        
        # 清空
        self.app.clear()
        
        # 验证是否清空
        input_content = self.app.input_text.get(1.0, tk.END).strip()
        self.assertEqual(input_content, "")
        
        output_content = self.app.output_text.get(1.0, tk.END).strip()
        self.assertEqual(output_content, "")
        
        # 验证状态是否重置
        self.assertEqual(self.app.status_var.get(), "就绪")
    
    def test_empty_input(self):
        """测试空输入情况"""
        # 确保输入为空
        self.app.input_text.delete(1.0, tk.END)
        
        # 调用翻译方法
        self.app.translate()
        
        # 验证状态
        status = self.app.status_var.get()
        self.assertEqual(status, "请输入要翻译的内容")
    
    def test_format_result(self):
        """测试结果格式化功能"""
        # 测试正常数据
        test_data = {
            'data': [
                {'k': 'test', 'v': '测试'}, 
                {'k': 'hello', 'v': '你好'}
            ]
        }
        result = self.app.format_result(test_data)
        self.assertIn('test: 测试', result)
        self.assertIn('hello: 你好', result)
        
        # 测试空数据
        test_data_empty = {'data': []}
        result_empty = self.app.format_result(test_data_empty)
        self.assertEqual(result_empty, '未找到翻译结果')
        
        # 测试无效数据
        test_data_invalid = {'other': 'data'}
        result_invalid = self.app.format_result(test_data_invalid)
        self.assertEqual(result_invalid, '无效的响应数据')

if __name__ == '__main__':
    unittest.main()
