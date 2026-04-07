from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# 员工信息模型
class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee')
    employee_id = models.CharField(max_length=20, unique=True, verbose_name='员工编号')
    name = models.CharField(max_length=50, verbose_name='姓名')
    gender = models.CharField(max_length=10, choices=[('男', '男'), ('女', '女')], verbose_name='性别')
    department = models.CharField(max_length=100, verbose_name='部门')
    position = models.CharField(max_length=100, verbose_name='职位')
    hire_date = models.DateField(verbose_name='入职日期')
    phone = models.CharField(max_length=20, verbose_name='电话')
    email = models.EmailField(verbose_name='邮箱')
    address = models.CharField(max_length=200, verbose_name='地址')
    status = models.BooleanField(default=True, verbose_name='状态')
    
    class Meta:
        verbose_name = '员工信息'
        verbose_name_plural = '员工信息'
    
    def __str__(self):
        return f'{self.employee_id} - {self.name}'

# 工资结构模型
class SalaryStructure(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='工资结构名称')
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='基本工资')
    allowance = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='津贴')
    bonus = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='奖金')
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2, verbose_name='税率')
    social_security_rate = models.DecimalField(max_digits=5, decimal_places=2, verbose_name='社保费率')
    housing_fund_rate = models.DecimalField(max_digits=5, decimal_places=2, verbose_name='公积金费率')
    
    class Meta:
        verbose_name = '工资结构'
        verbose_name_plural = '工资结构'
    
    def __str__(self):
        return self.name

# 考勤模型
class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField(verbose_name='日期')
    status = models.CharField(max_length=20, choices=[('正常', '正常'), ('迟到', '迟到'), ('早退', '早退'), ('旷工', '旷工'), ('请假', '请假')], verbose_name='状态')
    hours = models.DecimalField(max_digits=4, decimal_places=1, verbose_name='工作小时')
    
    class Meta:
        verbose_name = '考勤记录'
        verbose_name_plural = '考勤记录'
        unique_together = ('employee', 'date')
    
    def __str__(self):
        return f'{self.employee.name} - {self.date}'

# 绩效模型
class Performance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='performances')
    period = models.CharField(max_length=20, verbose_name='考核周期')
    score = models.DecimalField(max_digits=5, decimal_places=2, verbose_name='绩效分数')
    level = models.CharField(max_length=20, choices=[('优秀', '优秀'), ('良好', '良好'), ('合格', '合格'), ('不合格', '不合格')], verbose_name='绩效等级')
    comment = models.TextField(verbose_name='评语')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '绩效记录'
        verbose_name_plural = '绩效记录'
    
    def __str__(self):
        return f'{self.employee.name} - {self.period}'

# 工资计算模型
class SalaryCalculation(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='salary_calculations')
    period = models.CharField(max_length=20, verbose_name='计算周期')
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='基本工资')
    allowance = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='津贴')
    bonus = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='奖金')
    performance_bonus = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='绩效奖金')
    social_security = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='社保')
    housing_fund = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='公积金')
    tax = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='个人所得税')
    total_salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='总工资')
    net_salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='实发工资')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '工资计算'
        verbose_name_plural = '工资计算'
    
    def __str__(self):
        return f'{self.employee.name} - {self.period}'

# 工资条模型
class SalarySlip(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='salary_slips')
    calculation = models.OneToOneField(SalaryCalculation, on_delete=models.CASCADE, related_name='salary_slip')
    generated_at = models.DateTimeField(auto_now_add=True, verbose_name='生成时间')
    status = models.CharField(max_length=20, choices=[('未发放', '未发放'), ('已发放', '已发放')], default='未发放', verbose_name='状态')
    issued_at = models.DateTimeField(null=True, blank=True, verbose_name='发放时间')
    
    class Meta:
        verbose_name = '工资条'
        verbose_name_plural = '工资条'
    
    def __str__(self):
        return f'{self.employee.name} - {self.calculation.period} - {self.status}'
