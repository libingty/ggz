from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Employee, SalaryStructure, SalaryCalculation, Attendance, Performance, SalarySlip
from .serializers import UserSerializer, EmployeeSerializer, RegisterSerializer, EmployeeCreateUpdateSerializer, SalaryStructureSerializer, SalaryCalculationSerializer, SalaryCalculationCreateUpdateSerializer, AttendanceSerializer, AttendanceCreateUpdateSerializer, PerformanceSerializer, PerformanceCreateUpdateSerializer, AttendanceStatsSerializer, PerformanceStatsSerializer, SalarySlipSerializer, SalarySlipCreateUpdateSerializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from django.db.models import Count, Sum
from django.utils import timezone
from django.http import HttpResponse
# 暂时注释掉WeasyPrint，因为Windows环境缺少依赖
# from weasyprint import HTML
from openpyxl import Workbook
import io

# 登录视图
class LoginView(APIView):
    permission_classes = []
    
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        
        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': UserSerializer(user).data
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'error': '用户名或密码错误'
            }, status=status.HTTP_401_UNAUTHORIZED)

# 注册视图
class RegisterView(APIView):
    permission_classes = []
    
    def post(self, request):
        import json
        print("Register request data:", json.dumps(request.data, ensure_ascii=False))
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': UserSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        else:
            print("Register serializer errors:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 获取用户信息视图
class UserInfoView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user = request.user
        try:
            employee = user.employee
            return Response({
                'user': UserSerializer(user).data,
                'employee': EmployeeSerializer(employee).data
            }, status=status.HTTP_200_OK)
        except:
            return Response({
                'user': UserSerializer(user).data
            }, status=status.HTTP_200_OK)

# 员工列表视图
class EmployeeListView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Employee.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return EmployeeSerializer
        elif self.request.method == 'POST':
            return EmployeeCreateUpdateSerializer

# 员工详情视图
class EmployeeDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Employee.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return EmployeeSerializer
        elif self.request.method in ['PUT', 'PATCH']:
            return EmployeeCreateUpdateSerializer

# 工资结构列表视图
class SalaryStructureListView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = SalaryStructure.objects.all()
    serializer_class = SalaryStructureSerializer

# 工资结构详情视图
class SalaryStructureDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = SalaryStructure.objects.all()
    serializer_class = SalaryStructureSerializer

# 工资计算列表视图
class SalaryCalculationListView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = SalaryCalculation.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return SalaryCalculationSerializer
        elif self.request.method == 'POST':
            return SalaryCalculationCreateUpdateSerializer

# 工资计算详情视图
class SalaryCalculationDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = SalaryCalculation.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return SalaryCalculationSerializer
        elif self.request.method in ['PUT', 'PATCH']:
            return SalaryCalculationCreateUpdateSerializer

# 工资自动计算视图
class SalaryAutoCalculateView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        employee_id = request.data.get('employee_id')
        period = request.data.get('period')
        structure_id = request.data.get('structure_id')
        
        try:
            employee = Employee.objects.get(id=employee_id)
            structure = SalaryStructure.objects.get(id=structure_id)
            
            # 计算工资
            basic_salary = structure.basic_salary
            allowance = structure.allowance
            bonus = structure.bonus
            
            # 计算绩效奖金（这里简化处理，实际应该根据绩效等级计算）
            performance_bonus = 0
            
            # 计算社保和公积金
            social_security = basic_salary * (structure.social_security_rate / 100)
            housing_fund = basic_salary * (structure.housing_fund_rate / 100)
            
            # 计算总工资
            total_salary = basic_salary + allowance + bonus + performance_bonus
            
            # 计算个人所得税（这里简化处理，实际应该按照税法规定计算）
            taxable_income = total_salary - social_security - housing_fund - 5000  # 5000为起征点
            if taxable_income > 0:
                tax = taxable_income * (structure.tax_rate / 100)
            else:
                tax = 0
            
            # 计算实发工资
            net_salary = total_salary - social_security - housing_fund - tax
            
            # 创建工资计算记录
            calculation = SalaryCalculation.objects.create(
                employee=employee,
                period=period,
                basic_salary=basic_salary,
                allowance=allowance,
                bonus=bonus,
                performance_bonus=performance_bonus,
                social_security=social_security,
                housing_fund=housing_fund,
                tax=tax,
                total_salary=total_salary,
                net_salary=net_salary
            )
            
            return Response({
                'calculation': SalaryCalculationSerializer(calculation).data
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

# 考勤记录列表视图
class AttendanceListView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Attendance.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return AttendanceSerializer
        elif self.request.method == 'POST':
            return AttendanceCreateUpdateSerializer

# 考勤记录详情视图
class AttendanceDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Attendance.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return AttendanceSerializer
        elif self.request.method in ['PUT', 'PATCH']:
            return AttendanceCreateUpdateSerializer

# 绩效记录列表视图
class PerformanceListView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Performance.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PerformanceSerializer
        elif self.request.method == 'POST':
            return PerformanceCreateUpdateSerializer

# 绩效记录详情视图
class PerformanceDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Performance.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PerformanceSerializer
        elif self.request.method in ['PUT', 'PATCH']:
            return PerformanceCreateUpdateSerializer

# 考勤统计视图
class AttendanceStatsView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        department = request.query_params.get('department')
        
        queryset = Attendance.objects.all()
        if start_date:
            queryset = queryset.filter(date__gte=start_date)
        if end_date:
            queryset = queryset.filter(date__lte=end_date)
        if department:
            queryset = queryset.filter(employee__department=department)
        
        # 按员工分组统计
        stats = []
        employees = Employee.objects.all()
        if department:
            employees = employees.filter(department=department)
        
        for employee in employees:
            employee_attendances = queryset.filter(employee=employee)
            total_days = employee_attendances.count()
            normal_days = employee_attendances.filter(status='正常').count()
            late_days = employee_attendances.filter(status='迟到').count()
            early_leave_days = employee_attendances.filter(status='早退').count()
            absent_days = employee_attendances.filter(status='旷工').count()
            leave_days = employee_attendances.filter(status='请假').count()
            total_hours = employee_attendances.aggregate(Sum('hours'))['hours__sum'] or 0
            
            stat_data = {
                'employee_id': employee.employee_id,
                'employee_name': employee.name,
                'total_days': total_days,
                'normal_days': normal_days,
                'late_days': late_days,
                'early_leave_days': early_leave_days,
                'absent_days': absent_days,
                'leave_days': leave_days,
                'total_hours': total_hours
            }
            stats.append(stat_data)
        
        serializer = AttendanceStatsSerializer(stats, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# 绩效统计视图
class PerformanceStatsView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        period = request.query_params.get('period')
        department = request.query_params.get('department')
        
        queryset = Performance.objects.all()
        if period:
            queryset = queryset.filter(period=period)
        if department:
            queryset = queryset.filter(employee__department=department)
        
        # 按员工分组统计
        stats = []
        employees = Employee.objects.all()
        if department:
            employees = employees.filter(department=department)
        
        for employee in employees:
            employee_performance = queryset.filter(employee=employee).order_by('-created_at').first()
            if employee_performance:
                stat_data = {
                    'employee_id': employee.employee_id,
                    'employee_name': employee.name,
                    'period': employee_performance.period,
                    'score': employee_performance.score,
                    'level': employee_performance.level
                }
                stats.append(stat_data)
        
        serializer = PerformanceStatsSerializer(stats, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# 工资条列表视图
class SalarySlipListView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = SalarySlip.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return SalarySlipSerializer
        elif self.request.method == 'POST':
            return SalarySlipCreateUpdateSerializer

# 工资条详情视图
class SalarySlipDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = SalarySlip.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return SalarySlipSerializer
        elif self.request.method in ['PUT', 'PATCH']:
            return SalarySlipCreateUpdateSerializer

# 工资条生成视图
class SalarySlipGenerateView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        employee_id = request.data.get('employee_id')
        calculation_id = request.data.get('calculation_id')
        
        try:
            employee = Employee.objects.get(id=employee_id)
            calculation = SalaryCalculation.objects.get(id=calculation_id)
            
            # 检查是否已经生成过工资条
            existing_slip = SalarySlip.objects.filter(employee=employee, calculation=calculation).first()
            if existing_slip:
                return Response({
                    'error': '该工资计算已经生成过工资条'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # 创建工资条
            slip = SalarySlip.objects.create(
                employee=employee,
                calculation=calculation
            )
            
            return Response({
                'slip': SalarySlipSerializer(slip).data
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

# 工资条PDF导出视图
class SalarySlipPDFExportView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        try:
            slip = SalarySlip.objects.get(id=pk)
            
            # 生成HTML内容
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>工资条</title>
                <style>
                    body {
                        font-family: Arial, sans-serif;
                        margin: 20px;
                    }
                    .container {
                        width: 800px;
                        margin: 0 auto;
                        border: 1px solid #ccc;
                        padding: 20px;
                    }
                    .header {
                        text-align: center;
                        margin-bottom: 20px;
                    }
                    .info {
                        margin-bottom: 20px;
                    }
                    .info-item {
                        display: flex;
                        margin-bottom: 10px;
                    }
                    .info-label {
                        width: 150px;
                        font-weight: bold;
                    }
                    .table {
                        width: 100%;
                        border-collapse: collapse;
                        margin-top: 20px;
                    }
                    .table th,
                    .table td {
                        border: 1px solid #ccc;
                        padding: 8px;
                        text-align: left;
                    }
                    .table th {
                        background-color: #f2f2f2;
                    }
                    .total {
                        margin-top: 20px;
                        text-align: right;
                        font-weight: bold;
                    }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>工资条</h1>
                    </div>
                    <div class="info">
                        <div class="info-item">
                            <div class="info-label">员工编号:</div>
                            <div>{slip.employee.employee_id}</div>
                        </div>
                        <div class="info-item">
                            <div class="info-label">员工姓名:</div>
                            <div>{slip.employee.name}</div>
                        </div>
                        <div class="info-item">
                            <div class="info-label">部门:</div>
                            <div>{slip.employee.department}</div>
                        </div>
                        <div class="info-item">
                            <div class="info-label">职位:</div>
                            <div>{slip.employee.position}</div>
                        </div>
                        <div class="info-item">
                            <div class="info-label">计算周期:</div>
                            <div>{slip.calculation.period}</div>
                        </div>
                    </div>
                    <table class="table">
                        <thead>
                            <tr>
                                <th>项目</th>
                                <th>金额</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>基本工资</td>
                                <td>{slip.calculation.basic_salary}</td>
                            </tr>
                            <tr>
                                <td>津贴</td>
                                <td>{slip.calculation.allowance}</td>
                            </tr>
                            <tr>
                                <td>奖金</td>
                                <td>{slip.calculation.bonus}</td>
                            </tr>
                            <tr>
                                <td>绩效奖金</td>
                                <td>{slip.calculation.performance_bonus}</td>
                            </tr>
                            <tr>
                                <td>社保</td>
                                <td>-{slip.calculation.social_security}</td>
                            </tr>
                            <tr>
                                <td>公积金</td>
                                <td>-{slip.calculation.housing_fund}</td>
                            </tr>
                            <tr>
                                <td>个人所得税</td>
                                <td>-{slip.calculation.tax}</td>
                            </tr>
                        </tbody>
                    </table>
                    <div class="total">
                        实发工资: {slip.calculation.net_salary}
                    </div>
                </div>
            </body>
            </html>
            """
            
            # 暂时返回HTML内容，因为Windows环境缺少WeasyPrint依赖
            # 生成PDF
            # html = HTML(string=html_content)
            # pdf_buffer = io.BytesIO()
            # html.write_pdf(pdf_buffer)
            # pdf_buffer.seek(0)
            
            # 返回HTML响应
            response = HttpResponse(html_content, content_type='text/html')
            response['Content-Disposition'] = f'attachment; filename=salary_slip_{slip.employee.employee_id}_{slip.calculation.period}.html'
            return response
        except Exception as e:
            return Response({
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

# 工资条Excel导出视图
class SalarySlipExcelExportView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        period = request.query_params.get('period')
        
        queryset = SalarySlip.objects.all()
        if period:
            queryset = queryset.filter(calculation__period=period)
        
        # 创建Excel工作簿
        wb = Workbook()
        ws = wb.active
        ws.title = '工资条'
        
        # 写入表头
        ws.append(['员工编号', '员工姓名', '部门', '职位', '计算周期', '基本工资', '津贴', '奖金', '绩效奖金', '社保', '公积金', '个人所得税', '总工资', '实发工资', '生成时间', '状态'])
        
        # 写入数据
        for slip in queryset:
            ws.append([
                slip.employee.employee_id,
                slip.employee.name,
                slip.employee.department,
                slip.employee.position,
                slip.calculation.period,
                slip.calculation.basic_salary,
                slip.calculation.allowance,
                slip.calculation.bonus,
                slip.calculation.performance_bonus,
                slip.calculation.social_security,
                slip.calculation.housing_fund,
                slip.calculation.tax,
                slip.calculation.total_salary,
                slip.calculation.net_salary,
                slip.generated_at.strftime('%Y-%m-%d %H:%M:%S'),
                slip.status
            ])
        
        # 保存Excel到内存
        excel_buffer = io.BytesIO()
        wb.save(excel_buffer)
        excel_buffer.seek(0)
        
        # 返回Excel响应
        response = HttpResponse(excel_buffer, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = f'attachment; filename=salary_slips_{period if period else "all"}.xlsx'
        return response

