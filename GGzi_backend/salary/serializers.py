from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Employee, SalaryStructure, SalaryCalculation, Attendance, Performance, SalarySlip

# 用户序列化器
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

# 员工序列化器
class EmployeeSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    
    class Meta:
        model = Employee
        fields = '__all__'

# 员工创建/更新序列化器
class EmployeeCreateUpdateSerializer(serializers.ModelSerializer):
    username = serializers.CharField(max_length=150, required=True)
    password = serializers.CharField(max_length=128, write_only=True, required=False)
    email = serializers.EmailField(required=True)
    
    class Meta:
        model = Employee
        fields = ['employee_id', 'name', 'gender', 'department', 'position', 'hire_date', 'phone', 'email', 'address', 'status', 'username', 'password']
    
    def create(self, validated_data):
        # 创建用户
        user = User.objects.create(
            username=validated_data['username'],
            email=validated_data['email']
        )
        if 'password' in validated_data:
            user.set_password(validated_data['password'])
            user.save()
        
        # 创建员工信息
        employee = Employee.objects.create(
            user=user,
            employee_id=validated_data['employee_id'],
            name=validated_data['name'],
            gender=validated_data['gender'],
            department=validated_data['department'],
            position=validated_data['position'],
            hire_date=validated_data['hire_date'],
            phone=validated_data['phone'],
            email=validated_data['email'],
            address=validated_data['address'],
            status=validated_data.get('status', True)
        )
        
        return employee
    
    def update(self, instance, validated_data):
        # 更新用户信息
        if 'username' in validated_data:
            instance.user.username = validated_data['username']
        if 'email' in validated_data:
            instance.user.email = validated_data['email']
        if 'password' in validated_data:
            instance.user.set_password(validated_data['password'])
        instance.user.save()
        
        # 更新员工信息
        for field in ['employee_id', 'name', 'gender', 'department', 'position', 'hire_date', 'phone', 'email', 'address', 'status']:
            if field in validated_data:
                setattr(instance, field, validated_data[field])
        instance.save()
        
        return instance

# 注册序列化器
class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150, required=True)
    password = serializers.CharField(max_length=128, write_only=True, required=True)
    email = serializers.EmailField(required=True)
    employee_id = serializers.CharField(max_length=20, required=True)
    name = serializers.CharField(max_length=50, required=True)
    gender = serializers.CharField(max_length=10, required=True)
    department = serializers.CharField(max_length=100, required=True)
    position = serializers.CharField(max_length=100, required=True)
    hire_date = serializers.DateField(required=True)
    phone = serializers.CharField(max_length=20, required=True)
    address = serializers.CharField(max_length=200, required=True)
    
    def validate(self, data):
        # 验证用户名是否已存在
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError({'username': '用户名已存在'})
        
        # 验证邮箱是否已存在
        if User.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError({'email': '邮箱已存在'})
        
        # 验证员工编号是否已存在
        if Employee.objects.filter(employee_id=data['employee_id']).exists():
            raise serializers.ValidationError({'employee_id': '员工编号已存在'})
        
        return data
    
    def create(self, validated_data):
        # 创建用户
        user = User.objects.create(
            username=validated_data['username'],
            email=validated_data['email']
        )
        user.set_password(validated_data['password'])
        user.save()
        
        # 创建员工信息
        employee = Employee.objects.create(
            user=user,
            employee_id=validated_data['employee_id'],
            name=validated_data['name'],
            gender=validated_data['gender'],
            department=validated_data['department'],
            position=validated_data['position'],
            hire_date=validated_data['hire_date'],
            phone=validated_data['phone'],
            email=validated_data['email'],
            address=validated_data['address']
        )
        
        return user

# 工资结构序列化器
class SalaryStructureSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryStructure
        fields = '__all__'

# 工资计算序列化器
class SalaryCalculationSerializer(serializers.ModelSerializer):
    employee = EmployeeSerializer()
    
    class Meta:
        model = SalaryCalculation
        fields = '__all__'

# 工资计算创建/更新序列化器
class SalaryCalculationCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryCalculation
        fields = ['employee', 'period', 'basic_salary', 'allowance', 'bonus', 'performance_bonus', 'social_security', 'housing_fund', 'tax', 'total_salary', 'net_salary']

# 考勤记录序列化器
class AttendanceSerializer(serializers.ModelSerializer):
    employee = EmployeeSerializer()
    
    class Meta:
        model = Attendance
        fields = '__all__'

# 考勤记录创建/更新序列化器
class AttendanceCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['employee', 'date', 'status', 'hours']

# 绩效记录序列化器
class PerformanceSerializer(serializers.ModelSerializer):
    employee = EmployeeSerializer()
    
    class Meta:
        model = Performance
        fields = '__all__'

# 绩效记录创建/更新序列化器
class PerformanceCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Performance
        fields = ['employee', 'period', 'score', 'level', 'comment']

# 考勤统计序列化器
class AttendanceStatsSerializer(serializers.Serializer):
    employee_id = serializers.CharField()
    employee_name = serializers.CharField()
    total_days = serializers.IntegerField()
    normal_days = serializers.IntegerField()
    late_days = serializers.IntegerField()
    early_leave_days = serializers.IntegerField()
    absent_days = serializers.IntegerField()
    leave_days = serializers.IntegerField()
    total_hours = serializers.DecimalField(max_digits=10, decimal_places=1)

# 绩效统计序列化器
class PerformanceStatsSerializer(serializers.Serializer):
    employee_id = serializers.CharField()
    employee_name = serializers.CharField()
    period = serializers.CharField()
    score = serializers.DecimalField(max_digits=5, decimal_places=2)
    level = serializers.CharField()

# 工资条序列化器
class SalarySlipSerializer(serializers.ModelSerializer):
    employee = EmployeeSerializer()
    calculation = SalaryCalculationSerializer()
    
    class Meta:
        model = SalarySlip
        fields = '__all__'

# 工资条创建/更新序列化器
class SalarySlipCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalarySlip
        fields = ['employee', 'calculation', 'status', 'issued_at']
