from django.urls import path
from .views import LoginView, RegisterView, UserInfoView, EmployeeListView, EmployeeDetailView, SalaryStructureListView, SalaryStructureDetailView, SalaryCalculationListView, SalaryCalculationDetailView, SalaryAutoCalculateView, AttendanceListView, AttendanceDetailView, PerformanceListView, PerformanceDetailView, AttendanceStatsView, PerformanceStatsView, SalarySlipListView, SalarySlipDetailView, SalarySlipGenerateView, SalarySlipPDFExportView, SalarySlipExcelExportView

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('userinfo/', UserInfoView.as_view(), name='userinfo'),
    path('employees/', EmployeeListView.as_view(), name='employee-list'),
    path('employees/<int:pk>/', EmployeeDetailView.as_view(), name='employee-detail'),
    path('salary-structures/', SalaryStructureListView.as_view(), name='salary-structure-list'),
    path('salary-structures/<int:pk>/', SalaryStructureDetailView.as_view(), name='salary-structure-detail'),
    path('salary-calculations/', SalaryCalculationListView.as_view(), name='salary-calculation-list'),
    path('salary-calculations/<int:pk>/', SalaryCalculationDetailView.as_view(), name='salary-calculation-detail'),
    path('salary-auto-calculate/', SalaryAutoCalculateView.as_view(), name='salary-auto-calculate'),
    path('attendances/', AttendanceListView.as_view(), name='attendance-list'),
    path('attendances/<int:pk>/', AttendanceDetailView.as_view(), name='attendance-detail'),
    path('attendance-stats/', AttendanceStatsView.as_view(), name='attendance-stats'),
    path('performances/', PerformanceListView.as_view(), name='performance-list'),
    path('performances/<int:pk>/', PerformanceDetailView.as_view(), name='performance-detail'),
    path('performance-stats/', PerformanceStatsView.as_view(), name='performance-stats'),
    path('salary-slips/', SalarySlipListView.as_view(), name='salary-slip-list'),
    path('salary-slips/<int:pk>/', SalarySlipDetailView.as_view(), name='salary-slip-detail'),
    path('salary-slips/generate/', SalarySlipGenerateView.as_view(), name='salary-slip-generate'),
    path('salary-slips/<int:pk>/pdf/', SalarySlipPDFExportView.as_view(), name='salary-slip-pdf'),
    path('salary-slips/excel/', SalarySlipExcelExportView.as_view(), name='salary-slip-excel'),
]
