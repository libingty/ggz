<template>
  <div class="stats-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>数据统计与可视化</h2>
        </div>
      </template>
      <div class="stats-section">
        <el-row :gutter="20">
          <el-col :span="6">
            <el-card class="stat-card">
              <template #header>
                <div class="stat-header">
                  <span>员工总数</span>
                </div>
              </template>
              <div class="stat-value">{{ stats.employeeCount }}</div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card">
              <template #header>
                <div class="stat-header">
                  <span>本月工资总额</span>
                </div>
              </template>
              <div class="stat-value">{{ stats.monthlySalaryTotal }}</div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card">
              <template #header>
                <div class="stat-header">
                  <span>本月平均工资</span>
                </div>
              </template>
              <div class="stat-value">{{ stats.monthlyAverageSalary }}</div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card">
              <template #header>
                <div class="stat-header">
                  <span>工资条总数</span>
                </div>
              </template>
              <div class="stat-value">{{ stats.salarySlipCount }}</div>
            </el-card>
          </el-col>
        </el-row>
      </div>
      <div class="charts-section">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-card class="chart-card">
              <template #header>
                <div class="chart-header">
                  <span>部门工资分布</span>
                </div>
              </template>
              <div ref="deptChartRef" class="chart"></div>
            </el-card>
          </el-col>
          <el-col :span="12">
            <el-card class="chart-card">
              <template #header>
                <div class="chart-header">
                  <span>月度工资趋势</span>
                </div>
              </template>
              <div ref="trendChartRef" class="chart"></div>
            </el-card>
          </el-col>
        </el-row>
        <el-row :gutter="20" style="margin-top: 20px;">
          <el-col :span="12">
            <el-card class="chart-card">
              <template #header>
                <div class="chart-header">
                  <span>工资结构分析</span>
                </div>
              </template>
              <div ref="structureChartRef" class="chart"></div>
            </el-card>
          </el-col>
          <el-col :span="12">
            <el-card class="chart-card">
              <template #header>
                <div class="chart-header">
                  <span>员工工资分布</span>
                </div>
              </template>
              <div ref="salaryDistChartRef" class="chart"></div>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted } from 'vue'
import { ElMessage } from 'element-plus'
import * as echarts from 'echarts'

export default {
  name: 'Stats',
  setup() {
    const stats = ref({
      employeeCount: 0,
      monthlySalaryTotal: 0,
      monthlyAverageSalary: 0,
      salarySlipCount: 0
    })
    const deptChartRef = ref(null)
    const trendChartRef = ref(null)
    const structureChartRef = ref(null)
    const salaryDistChartRef = ref(null)
    let deptChart = null
    let trendChart = null
    let structureChart = null
    let salaryDistChart = null
    
    const getStats = async () => {
      try {
        // 模拟数据，实际应该从API获取
        stats.value = {
          employeeCount: 50,
          monthlySalaryTotal: 250000,
          monthlyAverageSalary: 5000,
          salarySlipCount: 50
        }
      } catch (error) {
        ElMessage.error('获取统计数据失败')
      }
    }
    
    const initCharts = () => {
      // 部门工资分布图表
      if (deptChartRef.value) {
        deptChart = echarts.init(deptChartRef.value)
        deptChart.setOption({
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
                { value: 80000, name: '技术部' },
                { value: 60000, name: '销售部' },
                { value: 50000, name: '财务部' },
                { value: 30000, name: '人力资源部' },
                { value: 30000, name: '行政部' }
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
      }
      
      // 月度工资趋势图表
      if (trendChartRef.value) {
        trendChart = echarts.init(trendChartRef.value)
        trendChart.setOption({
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
              data: [220000, 230000, 240000, 250000, 260000, 270000],
              type: 'line',
              smooth: true
            }
          ]
        })
      }
      
      // 工资结构分析图表
      if (structureChartRef.value) {
        structureChart = echarts.init(structureChartRef.value)
        structureChart.setOption({
          tooltip: {
            trigger: 'item'
          },
          legend: {
            orient: 'vertical',
            left: 'left'
          },
          series: [
            {
              name: '工资结构',
              type: 'pie',
              radius: '50%',
              data: [
                { value: 150000, name: '基本工资' },
                { value: 40000, name: '津贴' },
                { value: 30000, name: '奖金' },
                { value: 20000, name: '绩效奖金' },
                { value: 10000, name: '其他' }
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
      }
      
      // 员工工资分布图表
      if (salaryDistChartRef.value) {
        salaryDistChart = echarts.init(salaryDistChartRef.value)
        salaryDistChart.setOption({
          tooltip: {
            trigger: 'axis',
            axisPointer: {
              type: 'shadow'
            }
          },
          xAxis: {
            type: 'category',
            data: ['3000以下', '3000-5000', '5000-8000', '8000-10000', '10000以上']
          },
          yAxis: {
            type: 'value',
            name: '员工人数'
          },
          series: [
            {
              data: [5, 15, 20, 8, 2],
              type: 'bar'
            }
          ]
        })
      }
    }
    
    const handleResize = () => {
      deptChart && deptChart.resize()
      trendChart && trendChart.resize()
      structureChart && structureChart.resize()
      salaryDistChart && salaryDistChart.resize()
    }
    
    onMounted(() => {
      getStats()
      initCharts()
      window.addEventListener('resize', handleResize)
    })
    
    onUnmounted(() => {
      window.removeEventListener('resize', handleResize)
      deptChart && deptChart.dispose()
      trendChart && trendChart.dispose()
      structureChart && structureChart.dispose()
      salaryDistChart && salaryDistChart.dispose()
    })
    
    return {
      stats,
      deptChartRef,
      trendChartRef,
      structureChartRef,
      salaryDistChartRef
    }
  }
}
</script>

<style scoped>
.stats-container {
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

.stats-section {
  margin-top: 20px;
  margin-bottom: 20px;
}

.stat-card {
  height: 120px;
}

.stat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #303133;
  margin-top: 20px;
  text-align: center;
}

.charts-section {
  margin-top: 20px;
}

.chart-card {
  height: 300px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.chart {
  width: 100%;
  height: 250px;
}
</style>
