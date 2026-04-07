<template>
  <div class="performances-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>绩效管理</h2>
          <el-button type="primary" @click="openAddDialog">添加绩效评估</el-button>
        </div>
      </template>
      <el-table :data="performances" style="width: 100%">
        <el-table-column prop="employee.name" label="员工姓名" width="120" />
        <el-table-column prop="period" label="评估周期" width="120" />
        <el-table-column prop="score" label="绩效分数" width="100" />
        <el-table-column prop="level" label="绩效等级" width="100">
          <template #default="scope">
            <el-tag :type="scope.row.level === '优秀' ? 'success' : scope.row.level === '良好' ? 'primary' : scope.row.level === '一般' ? 'warning' : 'danger'">{{ scope.row.level }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="bonus" label="绩效奖金" width="100" />
        <el-table-column prop="notes" label="备注" />
        <el-table-column label="操作" width="150">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deletePerformance(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加绩效评估对话框 -->
    <el-dialog v-model="addDialogVisible" title="添加绩效评估">
      <el-form :model="performanceForm" :rules="rules" ref="performanceFormRef" label-width="120px">
        <el-form-item label="员工" prop="employee">
          <el-select v-model="performanceForm.employee" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="评估周期" prop="period">
          <el-input v-model="performanceForm.period" placeholder="请输入评估周期（如：2023-01）" />
        </el-form-item>
        <el-form-item label="绩效分数" prop="score">
          <el-input v-model.number="performanceForm.score" type="number" placeholder="请输入绩效分数" />
        </el-form-item>
        <el-form-item label="绩效等级" prop="level">
          <el-select v-model="performanceForm.level" placeholder="请选择绩效等级">
            <el-option label="优秀" value="优秀" />
            <el-option label="良好" value="良好" />
            <el-option label="一般" value="一般" />
            <el-option label="不合格" value="不合格" />
          </el-select>
        </el-form-item>
        <el-form-item label="绩效奖金" prop="bonus">
          <el-input v-model.number="performanceForm.bonus" type="number" placeholder="请输入绩效奖金" />
        </el-form-item>
        <el-form-item label="备注" prop="notes">
          <el-input v-model="performanceForm.notes" type="textarea" placeholder="请输入备注" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="addDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="savePerformance">保存</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 编辑绩效评估对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑绩效评估">
      <el-form :model="performanceForm" :rules="rules" ref="performanceFormRef" label-width="120px">
        <el-form-item label="员工" prop="employee">
          <el-select v-model="performanceForm.employee" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="评估周期" prop="period">
          <el-input v-model="performanceForm.period" placeholder="请输入评估周期（如：2023-01）" />
        </el-form-item>
        <el-form-item label="绩效分数" prop="score">
          <el-input v-model.number="performanceForm.score" type="number" placeholder="请输入绩效分数" />
        </el-form-item>
        <el-form-item label="绩效等级" prop="level">
          <el-select v-model="performanceForm.level" placeholder="请选择绩效等级">
            <el-option label="优秀" value="优秀" />
            <el-option label="良好" value="良好" />
            <el-option label="一般" value="一般" />
            <el-option label="不合格" value="不合格" />
          </el-select>
        </el-form-item>
        <el-form-item label="绩效奖金" prop="bonus">
          <el-input v-model.number="performanceForm.bonus" type="number" placeholder="请输入绩效奖金" />
        </el-form-item>
        <el-form-item label="备注" prop="notes">
          <el-input v-model="performanceForm.notes" type="textarea" placeholder="请输入备注" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updatePerformance">保存</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { performanceAPI, employeeAPI } from '../services/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Performances',
  setup() {
    const performances = ref([])
    const employees = ref([])
    const addDialogVisible = ref(false)
    const editDialogVisible = ref(false)
    const performanceForm = ref({
      id: '',
      employee: '',
      period: '',
      score: 0,
      level: '',
      bonus: 0,
      notes: ''
    })
    const performanceFormRef = ref(null)
    
    const rules = {
      employee: [
        { required: true, message: '请选择员工', trigger: 'blur' }
      ],
      period: [
        { required: true, message: '请输入评估周期', trigger: 'blur' }
      ],
      score: [
        { required: true, message: '请输入绩效分数', trigger: 'blur' }
      ],
      level: [
        { required: true, message: '请选择绩效等级', trigger: 'blur' }
      ],
      bonus: [
        { required: true, message: '请输入绩效奖金', trigger: 'blur' }
      ]
    }
    
    const getPerformances = async () => {
      try {
        const data = await performanceAPI.getPerformances()
        performances.value = data
      } catch (error) {
        ElMessage.error('获取绩效评估列表失败')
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
    
    const openAddDialog = () => {
      performanceForm.value = {
        id: '',
        employee: '',
        period: '',
        score: 0,
        level: '',
        bonus: 0,
        notes: ''
      }
      addDialogVisible.value = true
    }
    
    const openEditDialog = (row) => {
      performanceForm.value = {
        id: row.id,
        employee: row.employee.id,
        period: row.period,
        score: row.score,
        level: row.level,
        bonus: row.bonus,
        notes: row.notes
      }
      editDialogVisible.value = true
    }
    
    const savePerformance = async () => {
      try {
        await performanceAPI.createPerformance(performanceForm.value)
        ElMessage.success('添加绩效评估成功')
        addDialogVisible.value = false
        getPerformances()
      } catch (error) {
        ElMessage.error('添加绩效评估失败')
      }
    }
    
    const updatePerformance = async () => {
      try {
        await performanceAPI.updatePerformance(performanceForm.value.id, performanceForm.value)
        ElMessage.success('更新绩效评估成功')
        editDialogVisible.value = false
        getPerformances()
      } catch (error) {
        ElMessage.error('更新绩效评估失败')
      }
    }
    
    const deletePerformance = async (id) => {
      try {
        await performanceAPI.deletePerformance(id)
        ElMessage.success('删除绩效评估成功')
        getPerformances()
      } catch (error) {
        ElMessage.error('删除绩效评估失败')
      }
    }
    
    onMounted(() => {
      getPerformances()
      getEmployees()
    })
    
    return {
      performances,
      employees,
      addDialogVisible,
      editDialogVisible,
      performanceForm,
      performanceFormRef,
      rules,
      getPerformances,
      getEmployees,
      openAddDialog,
      openEditDialog,
      savePerformance,
      updatePerformance,
      deletePerformance
    }
  }
}
</script>

<style scoped>
.performances-container {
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
