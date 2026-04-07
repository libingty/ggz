<template>
  <div class="salary-calculations-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>工资计算管理</h2>
          <el-button type="primary" @click="openAddDialog">添加工资计算</el-button>
        </div>
      </template>
      <el-table :data="salaryCalculations" style="width: 100%">
        <el-table-column prop="employee.name" label="员工姓名" width="120" />
        <el-table-column prop="period" label="计算周期" width="120" />
        <el-table-column prop="basic_salary" label="基本工资" width="100" />
        <el-table-column prop="allowance" label="津贴" width="80" />
        <el-table-column prop="bonus" label="奖金" width="80" />
        <el-table-column prop="performance_bonus" label="绩效奖金" width="100" />
        <el-table-column prop="social_security" label="社保" width="80" />
        <el-table-column prop="housing_fund" label="公积金" width="80" />
        <el-table-column prop="tax" label="个人所得税" width="100" />
        <el-table-column prop="total_salary" label="总工资" width="100" />
        <el-table-column prop="net_salary" label="实发工资" width="100" />
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteSalaryCalculation(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加工资计算对话框 -->
    <el-dialog v-model="addDialogVisible" title="添加工资计算">
      <el-form :model="salaryCalculationForm" :rules="rules" ref="salaryCalculationFormRef" label-width="120px">
        <el-form-item label="员工" prop="employee">
          <el-select v-model="salaryCalculationForm.employee" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="计算周期" prop="period">
          <el-input v-model="salaryCalculationForm.period" placeholder="请输入计算周期（如：2023-01）" />
        </el-form-item>
        <el-form-item label="基本工资" prop="basic_salary">
          <el-input v-model.number="salaryCalculationForm.basic_salary" type="number" placeholder="请输入基本工资" />
        </el-form-item>
        <el-form-item label="津贴" prop="allowance">
          <el-input v-model.number="salaryCalculationForm.allowance" type="number" placeholder="请输入津贴" />
        </el-form-item>
        <el-form-item label="奖金" prop="bonus">
          <el-input v-model.number="salaryCalculationForm.bonus" type="number" placeholder="请输入奖金" />
        </el-form-item>
        <el-form-item label="绩效奖金" prop="performance_bonus">
          <el-input v-model.number="salaryCalculationForm.performance_bonus" type="number" placeholder="请输入绩效奖金" />
        </el-form-item>
        <el-form-item label="社保" prop="social_security">
          <el-input v-model.number="salaryCalculationForm.social_security" type="number" placeholder="请输入社保" />
        </el-form-item>
        <el-form-item label="公积金" prop="housing_fund">
          <el-input v-model.number="salaryCalculationForm.housing_fund" type="number" placeholder="请输入公积金" />
        </el-form-item>
        <el-form-item label="个人所得税" prop="tax">
          <el-input v-model.number="salaryCalculationForm.tax" type="number" placeholder="请输入个人所得税" />
        </el-form-item>
        <el-form-item label="总工资" prop="total_salary">
          <el-input v-model.number="salaryCalculationForm.total_salary" type="number" placeholder="请输入总工资" />
        </el-form-item>
        <el-form-item label="实发工资" prop="net_salary">
          <el-input v-model.number="salaryCalculationForm.net_salary" type="number" placeholder="请输入实发工资" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="addDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveSalaryCalculation">保存</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 编辑工资计算对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑工资计算">
      <el-form :model="salaryCalculationForm" :rules="rules" ref="salaryCalculationFormRef" label-width="120px">
        <el-form-item label="员工" prop="employee">
          <el-select v-model="salaryCalculationForm.employee" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="计算周期" prop="period">
          <el-input v-model="salaryCalculationForm.period" placeholder="请输入计算周期（如：2023-01）" />
        </el-form-item>
        <el-form-item label="基本工资" prop="basic_salary">
          <el-input v-model.number="salaryCalculationForm.basic_salary" type="number" placeholder="请输入基本工资" />
        </el-form-item>
        <el-form-item label="津贴" prop="allowance">
          <el-input v-model.number="salaryCalculationForm.allowance" type="number" placeholder="请输入津贴" />
        </el-form-item>
        <el-form-item label="奖金" prop="bonus">
          <el-input v-model.number="salaryCalculationForm.bonus" type="number" placeholder="请输入奖金" />
        </el-form-item>
        <el-form-item label="绩效奖金" prop="performance_bonus">
          <el-input v-model.number="salaryCalculationForm.performance_bonus" type="number" placeholder="请输入绩效奖金" />
        </el-form-item>
        <el-form-item label="社保" prop="social_security">
          <el-input v-model.number="salaryCalculationForm.social_security" type="number" placeholder="请输入社保" />
        </el-form-item>
        <el-form-item label="公积金" prop="housing_fund">
          <el-input v-model.number="salaryCalculationForm.housing_fund" type="number" placeholder="请输入公积金" />
        </el-form-item>
        <el-form-item label="个人所得税" prop="tax">
          <el-input v-model.number="salaryCalculationForm.tax" type="number" placeholder="请输入个人所得税" />
        </el-form-item>
        <el-form-item label="总工资" prop="total_salary">
          <el-input v-model.number="salaryCalculationForm.total_salary" type="number" placeholder="请输入总工资" />
        </el-form-item>
        <el-form-item label="实发工资" prop="net_salary">
          <el-input v-model.number="salaryCalculationForm.net_salary" type="number" placeholder="请输入实发工资" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updateSalaryCalculation">保存</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 自动计算工资对话框 -->
    <el-dialog v-model="autoCalculateDialogVisible" title="自动计算工资">
      <el-form :model="autoCalculateForm" :rules="autoCalculateRules" ref="autoCalculateFormRef" label-width="120px">
        <el-form-item label="员工" prop="employee_id">
          <el-select v-model="autoCalculateForm.employee_id" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="计算周期" prop="period">
          <el-input v-model="autoCalculateForm.period" placeholder="请输入计算周期（如：2023-01）" />
        </el-form-item>
        <el-form-item label="工资结构" prop="structure_id">
          <el-select v-model="autoCalculateForm.structure_id" placeholder="请选择工资结构">
            <el-option v-for="structure in salaryStructures" :key="structure.id" :label="structure.name" :value="structure.id" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="autoCalculateDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="autoCalculateSalary">计算</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { salaryCalculationAPI, employeeAPI, salaryStructureAPI } from '../services/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'SalaryCalculations',
  setup() {
    const salaryCalculations = ref([])
    const employees = ref([])
    const salaryStructures = ref([])
    const addDialogVisible = ref(false)
    const editDialogVisible = ref(false)
    const autoCalculateDialogVisible = ref(false)
    const salaryCalculationForm = ref({
      id: '',
      employee: '',
      period: '',
      basic_salary: 0,
      allowance: 0,
      bonus: 0,
      performance_bonus: 0,
      social_security: 0,
      housing_fund: 0,
      tax: 0,
      total_salary: 0,
      net_salary: 0
    })
    const autoCalculateForm = ref({
      employee_id: '',
      period: '',
      structure_id: ''
    })
    const salaryCalculationFormRef = ref(null)
    const autoCalculateFormRef = ref(null)
    
    const rules = {
      employee: [
        { required: true, message: '请选择员工', trigger: 'blur' }
      ],
      period: [
        { required: true, message: '请输入计算周期', trigger: 'blur' }
      ],
      basic_salary: [
        { required: true, message: '请输入基本工资', trigger: 'blur' }
      ],
      total_salary: [
        { required: true, message: '请输入总工资', trigger: 'blur' }
      ],
      net_salary: [
        { required: true, message: '请输入实发工资', trigger: 'blur' }
      ]
    }
    
    const autoCalculateRules = {
      employee_id: [
        { required: true, message: '请选择员工', trigger: 'blur' }
      ],
      period: [
        { required: true, message: '请输入计算周期', trigger: 'blur' }
      ],
      structure_id: [
        { required: true, message: '请选择工资结构', trigger: 'blur' }
      ]
    }
    
    const getSalaryCalculations = async () => {
      try {
        const data = await salaryCalculationAPI.getSalaryCalculations()
        salaryCalculations.value = data
      } catch (error) {
        ElMessage.error('获取工资计算列表失败')
      }
    }
    
    const getEmployees = async () => {
      try {
        const data = await employeeAPI.getEmployees()
        employees.value = data
      } catch (error) {
        ElMessage.error('获取员工列表失败')
      }
    }
    
    const getSalaryStructures = async () => {
      try {
        const data = await salaryStructureAPI.getSalaryStructures()
        salaryStructures.value = data
      } catch (error) {
        ElMessage.error('获取工资结构列表失败')
      }
    }
    
    const openAddDialog = () => {
      salaryCalculationForm.value = {
        id: '',
        employee: '',
        period: '',
        basic_salary: 0,
        allowance: 0,
        bonus: 0,
        performance_bonus: 0,
        social_security: 0,
        housing_fund: 0,
        tax: 0,
        total_salary: 0,
        net_salary: 0
      }
      addDialogVisible.value = true
    }
    
    const openEditDialog = (row) => {
      salaryCalculationForm.value = {
        id: row.id,
        employee: row.employee.id,
        period: row.period,
        basic_salary: row.basic_salary,
        allowance: row.allowance,
        bonus: row.bonus,
        performance_bonus: row.performance_bonus,
        social_security: row.social_security,
        housing_fund: row.housing_fund,
        tax: row.tax,
        total_salary: row.total_salary,
        net_salary: row.net_salary
      }
      editDialogVisible.value = true
    }
    
    const saveSalaryCalculation = async () => {
      try {
        await salaryCalculationAPI.createSalaryCalculation(salaryCalculationForm.value)
        ElMessage.success('添加工资计算成功')
        addDialogVisible.value = false
        getSalaryCalculations()
      } catch (error) {
        ElMessage.error('添加工资计算失败')
      }
    }
    
    const updateSalaryCalculation = async () => {
      try {
        await salaryCalculationAPI.updateSalaryCalculation(salaryCalculationForm.value.id, salaryCalculationForm.value)
        ElMessage.success('更新工资计算成功')
        editDialogVisible.value = false
        getSalaryCalculations()
      } catch (error) {
        ElMessage.error('更新工资计算失败')
      }
    }
    
    const deleteSalaryCalculation = async (id) => {
      try {
        await salaryCalculationAPI.deleteSalaryCalculation(id)
        ElMessage.success('删除工资计算成功')
        getSalaryCalculations()
      } catch (error) {
        ElMessage.error('删除工资计算失败')
      }
    }
    
    const autoCalculateSalary = async () => {
      try {
        const result = await salaryCalculationAPI.autoCalculate(autoCalculateForm.value)
        ElMessage.success('自动计算工资成功')
        autoCalculateDialogVisible.value = false
        getSalaryCalculations()
      } catch (error) {
        ElMessage.error('自动计算工资失败')
      }
    }
    
    onMounted(() => {
      getSalaryCalculations()
      getEmployees()
      getSalaryStructures()
    })
    
    return {
      salaryCalculations,
      employees,
      salaryStructures,
      addDialogVisible,
      editDialogVisible,
      autoCalculateDialogVisible,
      salaryCalculationForm,
      autoCalculateForm,
      salaryCalculationFormRef,
      autoCalculateFormRef,
      rules,
      autoCalculateRules,
      getSalaryCalculations,
      getEmployees,
      getSalaryStructures,
      openAddDialog,
      openEditDialog,
      saveSalaryCalculation,
      updateSalaryCalculation,
      deleteSalaryCalculation,
      autoCalculateSalary
    }
  }
}
</script>

<style scoped>
.salary-calculations-container {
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

.dialog-footer {
  text-align: right;
}
</style>
