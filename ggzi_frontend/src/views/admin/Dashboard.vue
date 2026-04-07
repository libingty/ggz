<template>
  <div class="dashboard-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>系统概览</h2>
        </div>
      </template>
      <div class="stats-grid">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-item">
            <div class="stat-value">{{ totalEmployees }}</div>
            <div class="stat-label">总员工数</div>
          </div>
        </el-card>
        <el-card shadow="hover" class="stat-card">
          <div class="stat-item">
            <div class="stat-value">{{ activeEmployees }}</div>
            <div class="stat-label">在职员工</div>
          </div>
        </el-card>
        <el-card shadow="hover" class="stat-card">
          <div class="stat-item">
            <div class="stat-value">{{ totalUsers }}</div>
            <div class="stat-label">总用户数</div>
          </div>
        </el-card>
        <el-card shadow="hover" class="stat-card">
          <div class="stat-item">
            <div class="stat-value">{{ totalSalarySlips }}</div>
            <div class="stat-label">工资条数量</div>
          </div>
        </el-card>
      </div>
      <div class="charts-container">
        <el-card shadow="hover" class="chart-card">
          <template #header>
            <div class="chart-header">
              <h3>部门工资分布</h3>
            </div>
          </template>
          <div class="chart-content">
            <div id="departmentSalaryChart" style="width: 100%; height: 300px;"></div>
          </div>
        </el-card>
        <el-card shadow="hover" class="chart-card">
          <template #header>
            <div class="chart-header">
              <h3>月度工资趋势</h3>
            </div>
          </template>
          <div class="chart-content">
            <div id="monthlySalaryChart" style="width: 100%; height: 300px;"></div>
          </div>
        </el-card>
      </div>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted } from 'vue'
import { employeeAPI, salarySlipAPI } from '../../services/api'
import { ElMessage } from 'element-plus'
import * as echarts from 'echarts'

export default {
  name: 'AdminDashboard',
  setup() {
    const totalEmployees = ref(0)
    const activeEmployees = ref(0)
    const totalUsers = ref(0)
    const totalSalarySlips = ref(0)
    let departmentSalaryChart = null
    let monthlySalaryChart = null
    
    const getStats = async () => {
      try {
        // 获取员工统计
        const employees = await employeeAPI.getEmployees()
        totalEmployees.value = employees.length
        activeEmployees.value = employees.filter(emp => emp.status).length
        
        // 获取工资条统计
        const salarySlips = await salarySlipAPI.getSalarySlips()
        totalSalarySlips.value = salarySlips.length
        
        // 假设用户数等于员工数
        totalUsers.value = employees.length
      } catch (error) {
        ElMessage.error('获取统计数据失败')
      }
    }
    
    const initCharts = () => {
      // 部门工资分布图表
      departmentSalaryChart = echarts.init(document.getElementById('departmentSalaryChart'))
      departmentSalaryChart.setOption({
        tooltip: {
          trigger: 'item'
        },
        legend: {
          orient: 'vertical',
          left: 'left'
        },
        series: [
          {
            name: '部门工资',
            type: 'pie',
            radius: '50%',
            data: [
              { value: 30000, name: '销售部' },
              { value: 25000, name: '技术部' },
              { value: 20000, name: '财务部' },
              { value: 15000, name: '人力资源部' },
              { value: 10000, name: '行政部' }
            ],
            emphasis: {
              itemStyle: {
                shadowBlur: 10,
                shadowOffsetX: 0,
                shadowColor: 'rgba(0, 0, 0, 0.5)'
              }
            }
          }
        ]
      })
      
      // 月度工资趋势图表
      monthlySalaryChart = echarts.init(document.getElementById('monthlySalaryChart'))
      monthlySalaryChart.setOption({
        tooltip: {
          trigger: 'axis'
        },
        xAxis: {
          type: 'category',
          data: ['1月', '2月', '3月', '4月', '5月', '6月']
        },
        yAxis: {
          type: 'value'
        },
        series: [
          {
            data: [120000, 132000, 101000, 134000, 90000, 230000],
            type: 'line'
          }
        ]
      })
    }
    
    const handleResize = () => {
      departmentSalaryChart?.resize()
      monthlySalaryChart?.resize()
    }
    
    onMounted(() => {
      getStats()
      initCharts()
      window.addEventListener('resize', handleResize)
    })
    
    onUnmounted(() => {
      window.removeEventListener('resize', handleResize)
      departmentSalaryChart?.dispose()
      monthlySalaryChart?.dispose()
    })
    
    return {
      totalEmployees,
      activeEmployees,
      totalUsers,
      totalSalarySlips
    }
  }
}
</script>

<style scoped>
.dashboard-container {
  width: 100%;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h2 {
  margin: 0;
  font-size: 18px;
  color: #303133;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 20px;
}

.stat-card {
  text-align: center;
}

.stat-item {
  padding: 20px;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #409EFF;
  margin-bottom: 10px;
}

.stat-label {
  font-size: 14px;
  color: #606266;
}

.charts-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 20px;
}

.chart-card {
  height: 350px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.chart-header h3 {
  margin: 0;
  font-size: 16px;
  color: #303133;
}

.chart-content {
  height: 300px;
}
</style>