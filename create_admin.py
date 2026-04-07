import os
import sys
import django

# 添加 GGzi_backend 目录到 Python 路径
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'GGzi_backend'))

# 设置 Django 环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'GGzi_backend.settings')
django.setup()

from django.contrib.auth.models import User
from salary.models import Employee

def create_admin():
    """创建管理员账号"""
    # 检查是否已有管理员账号
    if User.objects.filter(username='admin').exists():
        print('管理员账号已存在')
        user = User.objects.get(username='admin')
    else:
        # 创建管理员用户
        user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        # 创建对应的员工信息
        employee = Employee.objects.create(
            user=user,
            employee_id='001',
            name='管理员',
            gender='男',
            department='管理部',
            position='管理员',
            hire_date='2023-01-01',
            phone='13800138000',
            email='admin@example.com',
            status=True
        )
        print('管理员账号创建成功')
    
    # 输出管理员账号信息
    print('\n管理员账号信息：')
    print(f'用户名：{user.username}')
    print('密码：admin123')
    print(f'邮箱：{user.email}')
    print('\n登录方式：')
    print('1. 打开浏览器，访问 http://localhost:5173/')
    print('2. 在登录页面，开启"管理员登录"开关')
    print('3. 输入用户名和密码登录')

if __name__ == '__main__':
    create_admin()