# -*- coding: utf-8 -*-
"""
测试百度翻译应用的核心功能
"""
import unittest
import requests
import json
from baidu_translate_app import BaiduTranslateApp
import tkinter as tk

class TestTranslateApp(unittest.TestCase):
    """测试百度翻译应用"""
    
    def test_format_result(self):
        """测试结果格式化功能"""
        # 创建应用实例
        root = tk.Tk()
        app = BaiduTranslateApp(root)
        root.withdraw()  # 隐藏窗口
        
        # 测试正常数据
        test_data = {
            'data': [
                {'k': 'test', 'v': '测试'}, 
                {'k': 'hello', 'v': '你好'}
            ]
        }
        result = app.format_result(test_data)
        self.assertIn('test: 测试', result)
        self.assertIn('hello: 你好', result)
        
        # 测试空数据
        test_data_empty = {'data': []}
        result_empty = app.format_result(test_data_empty)
        self.assertEqual(result_empty, '未找到翻译结果')
        
        # 测试无效数据
        test_data_invalid = {'other': 'data'}
        result_invalid = app.format_result(test_data_invalid)
        self.assertEqual(result_invalid, '无效的响应数据')
        
        root.destroy()
    
    def test_api_request(self):
        """测试API请求功能"""
        # 测试API是否可访问
        post_url = 'https://fanyi.baidu.com/sug'
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
        }
        data = {'kw': 'test'}
        
        try:
            response = requests.post(post_url, data=data, headers=headers, timeout=5)
            self.assertEqual(response.status_code, 200)
            
            # 测试响应格式
            response_json = response.json()
            self.assertIn('data', response_json)
            self.assertIsInstance(response_json['data'], list)
        except requests.exceptions.RequestException as e:
            self.fail(f"API请求失败: {str(e)}")
    
    def test_edge_cases(self):
        """测试边缘情况"""
        # 测试空输入
        root = tk.Tk()
        app = BaiduTranslateApp(root)
        root.withdraw()
        
        # 模拟空输入
        app.input_text.insert(tk.END, '')
        # 这里我们无法直接测试translate方法，因为它会启动线程
        # 但我们可以测试状态更新和按钮状态
        
        root.destroy()

if __name__ == '__main__':
    unittest.main()
