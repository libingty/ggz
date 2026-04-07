import requests
import json

# 测试注册API
url = 'http://localhost:8000/api/register/'

# 测试数据
data = {
    'username': 'testuser',
    'password': 'testpassword123',
    'email': 'test@example.com',
    'employee_id': '123',
    'name': '测试用户',
    'gender': '男',
    'department': '销售',
    'position': '销售经理',
    'hire_date': '2023-01-01',
    'phone': '13800138000',
    'address': '北京市朝阳区'
}

# 发送请求
response = requests.post(url, json=data)

# 打印响应
print('Status code:', response.status_code)
print('Response headers:', dict(response.headers))
print('Response content:', response.content.decode('utf-8'))