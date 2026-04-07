<template>
  <div class="employees-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>员工管理</h2>
          <el-button type="primary" @click="openAddDialog">添加员工</el-button>
        </div>
      </template>
      <el-table :data="employees" style="width: 100%">
        <el-table-column prop="employee_id" label="员工编号" width="120" />
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="gender" label="性别" width="80" />
        <el-table-column prop="department" label="部门" width="150" />
        <el-table-column prop="position" label="职位" width="150" />
        <el-table-column prop="hire_date" label="入职日期" width="120" />
        <el-table-column prop="phone" label="电话" width="120" />
        <el-table-column prop="email" label="邮箱" width="180" />
        <el-table-column prop="status" label="状态" width="80">
          <template #default="scope">
            <el-tag :type="scope.row.status ? 'success' : 'danger'">
              {{ scope.row.status ? '在职' : '离职' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteEmployee(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加员工对话框 -->
    <el-dialog v-model="addDialogVisible" title="添加员工">
      <el-form :model="employeeForm" :rules="rules" ref="employeeFormRef" label-width="100px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="employeeForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="employeeForm.password" type="password" placeholder="请输入密码" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="employeeForm.email" type="email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="员工编号" prop="employee_id">
          <el-input v-model="employeeForm.employee_id" placeholder="请输入员工编号" />
        </el-form-item>
        <el-form-item label="姓名" prop="name">
          <el-input v-model="employeeForm.name" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="性别" prop="gender">
          <el-radio-group v-model="employeeForm.gender">
            <el-radio label="男">男</el-radio>
            <el-radio label="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="部门" prop="department">
          <el-input v-model="employeeForm.department" placeholder="请输入部门" />
        </el-form-item>
        <el-form-item label="职位" prop="position">
          <el-input v-model="employeeForm.position" placeholder="请输入职位" />
        </el-form-item>
        <el-form-item label="入职日期" prop="hire_date">
          <el-date-picker v-model="employeeForm.hire_date" type="date" placeholder="请选择入职日期" style="width: 100%" />
        </el-form-item>
        <el-form-item label="电话" prop="phone">
          <el-input v-model="employeeForm.phone" placeholder="请输入电话" />
        </el-form-item>
        <el-form-item label="地址" prop="address">
          <el-input v-model="employeeForm.address" placeholder="请输入地址" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-switch v-model="employeeForm.status" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="addDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveEmployee">保存</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 编辑员工对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑员工">
      <el-form :model="employeeForm" :rules="rules" ref="employeeFormRef" label-width="100px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="employeeForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="employeeForm.password" type="password" placeholder="请输入密码（可选）" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="employeeForm.email" type="email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="员工编号" prop="employee_id">
          <el-input v-model="employeeForm.employee_id" placeholder="请输入员工编号" />
        </el-form-item>
        <el-form-item label="姓名" prop="name">
          <el-input v-model="employeeForm.name" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="性别" prop="gender">
          <el-radio-group v-model="employeeForm.gender">
            <el-radio label="男">男</el-radio>
            <el-radio label="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="部门" prop="department">
          <el-input v-model="employeeForm.department" placeholder="请输入部门" />
        </el-form-item>
        <el-form-item label="职位" prop="position">
          <el-input v-model="employeeForm.position" placeholder="请输入职位" />
        </el-form-item>
        <el-form-item label="入职日期" prop="hire_date">
          <el-date-picker v-model="employeeForm.hire_date" type="date" placeholder="请选择入职日期" style="width: 100%" />
        </el-form-item>
        <el-form-item label="电话" prop="phone">
          <el-input v-model="employeeForm.phone" placeholder="请输入电话" />
        </el-form-item>
        <el-form-item label="地址" prop="address">
          <el-input v-model="employeeForm.address" placeholder="请输入地址" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-switch v-model="employeeForm.status" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updateEmployee">保存</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { employeeAPI } from '../services/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Employees',
  setup() {
    const employees = ref([])
    const addDialogVisible = ref(false)
    const editDialogVisible = ref(false)
    const employeeForm = ref({
      id: '',
      username: '',
      password: '',
      email: '',
      employee_id: '',
      name: '',
      gender: '男',
      department: '',
      position: '',
      hire_date: '',
      phone: '',
      address: '',
      status: true
    })
    const employeeFormRef = ref(null)
    
    const rules = {
      username: [
        { required: true, message: '请输入用户名', trigger: 'blur' }
      ],
      email: [
        { required: true, message: '请输入邮箱', trigger: 'blur' },
        { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
      ],
      employee_id: [
        { required: true, message: '请输入员工编号', trigger: 'blur' }
      ],
      name: [
        { required: true, message: '请输入姓名', trigger: 'blur' }
      ],
      department: [
        { required: true, message: '请输入部门', trigger: 'blur' }
      ],
      position: [
        { required: true, message: '请输入职位', trigger: 'blur' }
      ],
      hire_date: [
        { required: true, message: '请选择入职日期', trigger: 'blur' }
      ],
      phone: [
        { required: true, message: '请输入电话', trigger: 'blur' }
      ],
      address: [
        { required: true, message: '请输入地址', trigger: 'blur' }
      ]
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
      employeeForm.value = {
        id: '',
        username: '',
        password: '',
        email: '',
        employee_id: '',
        name: '',
        gender: '男',
        department: '',
        position: '',
        hire_date: '',
        phone: '',
        address: '',
        status: true
      }
      addDialogVisible.value = true
    }
    
    const openEditDialog = (row) => {
      employeeForm.value = {
        id: row.id,
        username: row.user.username,
        password: '',
        email: row.email,
        employee_id: row.employee_id,
        name: row.name,
        gender: row.gender,
        department: row.department,
        position: row.position,
        hire_date: row.hire_date,
        phone: row.phone,
        address: row.address,
        status: row.status
      }
      editDialogVisible.value = true
    }
    
    const saveEmployee = async () => {
      try {
        await employeeAPI.createEmployee(employeeForm.value)
        ElMessage.success('添加员工成功')
        addDialogVisible.value = false
        getEmployees()
      } catch (error) {
        ElMessage.error('添加员工失败')
      }
    }
    
    const updateEmployee = async () => {
      try {
        await employeeAPI.updateEmployee(employeeForm.value.id, employeeForm.value)
        ElMessage.success('更新员工成功')
        editDialogVisible.value = false
        getEmployees()
      } catch (error) {
        ElMessage.error('更新员工失败')
      }
    }
    
    const deleteEmployee = async (id) => {
      try {
        await employeeAPI.deleteEmployee(id)
        ElMessage.success('删除员工成功')
        getEmployees()
      } catch (error) {
        ElMessage.error('删除员工失败')
      }
    }
    
    onMounted(() => {
      getEmployees()
    })
    
    return {
      employees,
      addDialogVisible,
      editDialogVisible,
      employeeForm,
      employeeFormRef,
      rules,
      getEmployees,
      openAddDialog,
      openEditDialog,
      saveEmployee,
      updateEmployee,
      deleteEmployee
    }
  }
}
</script>

<style scoped>
.employees-container {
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
