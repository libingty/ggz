<template>
  <div class="salary-slips-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>工资条管理</h2>
        </div>
      </template>
      <el-table :data="salarySlips" style="width: 100%">
        <el-table-column prop="employee.name" label="员工姓名" width="120" />
        <el-table-column prop="calculation.period" label="计算周期" width="120" />
        <el-table-column prop="calculation.total_salary" label="总工资" width="100" />
        <el-table-column prop="calculation.net_salary" label="实发工资" width="100" />
        <el-table-column prop="generated_date" label="生成日期" width="150" />
        <el-table-column prop="status" label="状态" width="80">
          <template #default="scope">
            <el-tag :type="scope.row.status === '已发放' ? 'success' : 'info'">{{ scope.row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="300">
          <template #default="scope">
            <el-button type="primary" size="small" @click="viewSalarySlip(scope.row)">查看详情</el-button>
            <el-button size="small" @click="exportPDF(scope.row.id)">导出PDF</el-button>
            <el-button size="small" @click="exportExcel(scope.row.id)">导出Excel</el-button>
            <el-button type="success" size="small" @click="markAsSent(scope.row.id)">标记为已发放</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 工资条详情对话框 -->
    <el-dialog v-model="detailDialogVisible" title="工资条详情" width="600px">
      <div v-if="currentSalarySlip" class="salary-slip-detail">
        <div class="detail-header">
          <h3>工资条</h3>
          <p>生成日期：{{ currentSalarySlip.generated_date }}</p>
        </div>
        <div class="detail-info">
          <div class="info-item">
            <span class="label">员工姓名：</span>
            <span class="value">{{ currentSalarySlip.employee.name }}</span>
          </div>
          <div class="info-item">
            <span class="label">计算周期：</span>
            <span class="value">{{ currentSalarySlip.calculation.period }}</span>
          </div>
          <div class="info-item">
            <span class="label">部门：</span>
            <span class="value">{{ currentSalarySlip.employee.department }}</span>
          </div>
          <div class="info-item">
            <span class="label">职位：</span>
            <span class="value">{{ currentSalarySlip.employee.position }}</span>
          </div>
        </div>
        <div class="salary-details">
          <h4>工资详情</h4>
          <div class="detail-row">
            <div class="detail-item">
              <span class="label">基本工资：</span>
              <span class="value">{{ currentSalarySlip.calculation.basic_salary.toFixed(2) }}</span>
            </div>
            <div class="detail-item">
              <span class="label">津贴：</span>
              <span class="value">{{ currentSalarySlip.calculation.allowance.toFixed(2) }}</span>
            </div>
          </div>
          <div class="detail-row">
            <div class="detail-item">
              <span class="label">奖金：</span>
              <span class="value">{{ currentSalarySlip.calculation.bonus.toFixed(2) }}</span>
            </div>
            <div class="detail-item">
              <span class="label">绩效奖金：</span>
              <span class="value">{{ currentSalarySlip.calculation.performance_bonus.toFixed(2) }}</span>
            </div>
          </div>
          <div class="detail-row">
            <div class="detail-item">
              <span class="label">总工资：</span>
              <span class="value total">{{ currentSalarySlip.calculation.total_salary.toFixed(2) }}</span>
            </div>
          </div>
          <div class="detail-row">
            <div class="detail-item">
              <span class="label">社保：</span>
              <span class="value deduction">{{ currentSalarySlip.calculation.social_security.toFixed(2) }}</span>
            </div>
            <div class="detail-item">
              <span class="label">公积金：</span>
              <span class="value deduction">{{ currentSalarySlip.calculation.housing_fund.toFixed(2) }}</span>
            </div>
          </div>
          <div class="detail-row">
            <div class="detail-item">
              <span class="label">个人所得税：</span>
              <span class="value deduction">{{ currentSalarySlip.calculation.tax.toFixed(2) }}</span>
            </div>
          </div>
          <div class="detail-row">
            <div class="detail-item">
              <span class="label">实发工资：</span>
              <span class="value net">{{ currentSalarySlip.calculation.net_salary.toFixed(2) }}</span>
            </div>
          </div>
        </div>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="detailDialogVisible = false">关闭</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { salarySlipAPI } from '../services/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'SalarySlips',
  setup() {
    const salarySlips = ref([])
    const detailDialogVisible = ref(false)
    const currentSalarySlip = ref(null)
    
    const getSalarySlips = async () => {
      try {
        const data = await salarySlipAPI.getSalarySlips()
        salarySlips.value = data
      } catch (error) {
        ElMessage.error('获取工资条列表失败')
      }
    }
    
    const viewSalarySlip = (row) => {
      currentSalarySlip.value = row
      detailDialogVisible.value = true
    }
    
    const exportPDF = async (id) => {
      try {
        const response = await salarySlipAPI.exportPDF(id)
        const blob = new Blob([response.data], { type: 'application/pdf' })
        const url = window.URL.createObjectURL(blob)
        const link = document.createElement('a')
        link.href = url
        link.download = `工资条-${id}.pdf`
        link.click()
        window.URL.revokeObjectURL(url)
        ElMessage.success('导出PDF成功')
      } catch (error) {
        ElMessage.error('导出PDF失败')
      }
    }
    
    const exportExcel = async (id) => {
      try {
        const response = await salarySlipAPI.exportExcel(id)
        const blob = new Blob([response.data], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' })
        const url = window.URL.createObjectURL(blob)
        const link = document.createElement('a')
        link.href = url
        link.download = `工资条-${id}.xlsx`
        link.click()
        window.URL.revokeObjectURL(url)
        ElMessage.success('导出Excel成功')
      } catch (error) {
        ElMessage.error('导出Excel失败')
      }
    }
    
    const markAsSent = async (id) => {
      try {
        await salarySlipAPI.markAsSent(id)
        ElMessage.success('标记为已发放成功')
        getSalarySlips()
      } catch (error) {
        ElMessage.error('标记为已发放失败')
      }
    }
    
    onMounted(() => {
      getSalarySlips()
    })
    
    return {
      salarySlips,
      detailDialogVisible,
      currentSalarySlip,
      getSalarySlips,
      viewSalarySlip,
      exportPDF,
      exportExcel,
      markAsSent
    }
  }
}
</script>

<style scoped>
.salary-slips-container {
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

.salary-slip-detail {
  padding: 20px;
}

.detail-header {
  text-align: center;
  margin-bottom: 20px;
}

.detail-header h3 {
  margin: 0 0 10px 0;
  font-size: 20px;
  font-weight: bold;
}

.detail-info {
  margin-bottom: 20px;
  padding: 10px;
  background-color: #f5f7fa;
  border-radius: 4px;
}

.info-item {
  margin-bottom: 8px;
}

.label {
  display: inline-block;
  width: 80px;
  font-weight: bold;
}

.salary-details {
  border: 1px solid #e4e7ed;
  border-radius: 4px;
  padding: 15px;
}

.salary-details h4 {
  margin: 0 0 15px 0;
  font-size: 16px;
  font-weight: bold;
}

.detail-row {
  display: flex;
  margin-bottom: 10px;
}

.detail-item {
  flex: 1;
}

.detail-item .label {
  width: 120px;
}

.value.total {
  font-weight: bold;
  color: #303133;
}

.value.deduction {
  color: #f56c6c;
}

.value.net {
  font-weight: bold;
  color: #67c23a;
  font-size: 16px;
}

.dialog-footer {
  text-align: right;
}
</style>
