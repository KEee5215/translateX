# -*- coding: utf-8 -*-
import requests
import json
if __name__ == '__main__':
    post_url = 'https://fanyi.baidu.com/sug'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
    }
    sug = input('请输入要翻译的内容:')
    print(f'翻译内容: {sug}')
    data = {
        'kw': sug
    }
    response = requests.post(post_url, data=data, headers=headers)
    # 获取响应数据, json()方法返回的是dict数据类型
    dic_obj = response.json()
    
    # 解析并展示翻译结果
    print('\n翻译结果:')
    print('-' * 50)
    
    if dic_obj.get('errno') == 0 and 'data' in dic_obj:
        data_list = dic_obj['data']
        if data_list:
            for i, item in enumerate(data_list, 1):
                keyword = item.get('k', '')
                translation = item.get('v', '')
                print(f'[{i}] {keyword}:')
                print(f'  {translation}')
                print('-' * 50)
        else:
            print('未找到翻译结果')
    else:
        print('翻译失败，请稍后重试')
    
    # 持久化
    # json.dump(dic_obj, open(f'./{sug}.json', 'w', encoding='utf-8'),ensure_ascii=False)# ensure_ascii=False 保存中文
    
    # print(f'翻译成功,数据储存在{sug}.json文件中')