<template>
  <div class="attendances-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>考勤管理</h2>
          <el-button type="primary" @click="openAddDialog">添加考勤记录</el-button>
        </div>
      </template>
      <el-table :data="attendances" style="width: 100%">
        <el-table-column prop="employee.name" label="员工姓名" width="120" />
        <el-table-column prop="date" label="日期" width="120" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="scope">
            <el-tag :type="scope.row.status === '出勤' ? 'success' : scope.row.status === '缺勤' ? 'danger' : 'warning'">{{ scope.row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="hours" label="工作时长" width="100" />
        <el-table-column prop="notes" label="备注" />
        <el-table-column label="操作" width="150">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteAttendance(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加考勤记录对话框 -->
    <el-dialog v-model="addDialogVisible" title="添加考勤记录">
      <el-form :model="attendanceForm" :rules="rules" ref="attendanceFormRef" label-width="120px">
        <el-form-item label="员工" prop="employee">
          <el-select v-model="attendanceForm.employee" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期" prop="date">
          <el-date-picker v-model="attendanceForm.date" type="date" placeholder="请选择日期" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="attendanceForm.status" placeholder="请选择状态">
            <el-option label="出勤" value="出勤" />
            <el-option label="缺勤" value="缺勤" />
            <el-option label="迟到" value="迟到" />
            <el-option label="早退" value="早退" />
          </el-select>
        </el-form-item>
        <el-form-item label="工作时长" prop="hours">
          <el-input v-model.number="attendanceForm.hours" type="number" placeholder="请输入工作时长" />
        </el-form-item>
        <el-form-item label="备注" prop="notes">
          <el-input v-model="attendanceForm.notes" type="textarea" placeholder="请输入备注" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="addDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveAttendance">保存</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 编辑考勤记录对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑考勤记录">
      <el-form :model="attendanceForm" :rules="rules" ref="attendanceFormRef" label-width="120px">
        <el-form-item label="员工" prop="employee">
          <el-select v-model="attendanceForm.employee" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期" prop="date">
          <el-date-picker v-model="attendanceForm.date" type="date" placeholder="请选择日期" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="attendanceForm.status" placeholder="请选择状态">
            <el-option label="出勤" value="出勤" />
            <el-option label="缺勤" value="缺勤" />
            <el-option label="迟到" value="迟到" />
            <el-option label="早退" value="早退" />
          </el-select>
        </el-form-item>
        <el-form-item label="工作时长" prop="hours">
          <el-input v-model.number="attendanceForm.hours" type="number" placeholder="请输入工作时长" />
        </el-form-item>
        <el-form-item label="备注" prop="notes">
          <el-input v-model="attendanceForm.notes" type="textarea" placeholder="请输入备注" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updateAttendance">保存</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { attendanceAPI, employeeAPI } from '../services/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Attendances',
  setup() {
    const attendances = ref([])
    const employees = ref([])
    const addDialogVisible = ref(false)
    const editDialogVisible = ref(false)
    const attendanceForm = ref({
      id: '',
      employee: '',
      date: '',
      status: '',
      hours: 0,
      notes: ''
    })
    const attendanceFormRef = ref(null)
    
    const rules = {
      employee: [
        { required: true, message: '请选择员工', trigger: 'blur' }
      ],
      date: [
        { required: true, message: '请选择日期', trigger: 'blur' }
      ],
      status: [
        { required: true, message: '请选择状态', trigger: 'blur' }
      ],
      hours: [
        { required: true, message: '请输入工作时长', trigger: 'blur' }
      ]
    }
    
    const getAttendances = async () => {
      try {
        const data = await attendanceAPI.getAttendances()
        attendances.value = data
      } catch (error) {
        ElMessage.error('获取考勤记录列表失败')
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
      attendanceForm.value = {
        id: '',
        employee: '',
        date: '',
        status: '',
        hours: 0,
        notes: ''
      }
      addDialogVisible.value = true
    }
    
    const openEditDialog = (row) => {
      attendanceForm.value = {
        id: row.id,
        employee: row.employee.id,
        date: row.date,
        status: row.status,
        hours: row.hours,
        notes: row.notes
      }
      editDialogVisible.value = true
    }
    
    const saveAttendance = async () => {
      try {
        await attendanceAPI.createAttendance(attendanceForm.value)
        ElMessage.success('添加考勤记录成功')
        addDialogVisible.value = false
        getAttendances()
      } catch (error) {
        ElMessage.error('添加考勤记录失败')
      }
    }
    
    const updateAttendance = async () => {
      try {
        await attendanceAPI.updateAttendance(attendanceForm.value.id, attendanceForm.value)
        ElMessage.success('更新考勤记录成功')
        editDialogVisible.value = false
        getAttendances()
      } catch (error) {
        ElMessage.error('更新考勤记录失败')
      }
    }
    
    const deleteAttendance = async (id) => {
      try {
        await attendanceAPI.deleteAttendance(id)
        ElMessage.success('删除考勤记录成功')
        getAttendances()
      } catch (error) {
        ElMessage.error('删除考勤记录失败')
      }
    }
    
    onMounted(() => {
      getAttendances()
      getEmployees()
    })
    
    return {
      attendances,
      employees,
      addDialogVisible,
      editDialogVisible,
      attendanceForm,
      attendanceFormRef,
      rules,
      getAttendances,
      getEmployees,
      openAddDialog,
      openEditDialog,
      saveAttendance,
      updateAttendance,
      deleteAttendance
    }
  }
}
</script>

<style scoped>
.attendances-container {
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
