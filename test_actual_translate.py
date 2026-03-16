# -*- coding: utf-8 -*-
"""
测试实际的翻译功能
"""
import requests
import json

def test_baidu_translate():
    """测试百度翻译API"""
    post_url = 'https://fanyi.baidu.com/sug'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
    }
    
    test_words = ["test", "hello", "world", "python", "翻译"]
    
    print("测试百度翻译API...")
    for word in test_words:
        data = {'kw': word}
        try:
            response = requests.post(post_url, data=data, headers=headers, timeout=5)
            if response.status_code == 200:
                result = response.json()
                print(f"\n翻译 '{word}':")
                if 'data' in result and len(result['data']) > 0:
                    for item in result['data'][:3]:  # 只显示前3个结果
                        if 'k' in item and 'v' in item:
                            print(f"  {item['k']}: {item['v']}")
                else:
                    print("  未找到翻译结果")
            else:
                print(f"  错误: 响应状态码 {response.status_code}")
        except Exception as e:
            print(f"  错误: {str(e)}")

if __name__ == '__main__':
    test_baidu_translate()
