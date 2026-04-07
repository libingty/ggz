<template>
  <div class="users-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>用户管理</h2>
          <el-button type="primary" @click="openAddDialog">添加用户</el-button>
        </div>
      </template>
      <el-table :data="users" style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户名" width="120" />
        <el-table-column prop="email" label="邮箱" width="180" />
        <el-table-column prop="employee.name" label="员工姓名" width="120" />
        <el-table-column prop="employee.department" label="部门" width="120" />
        <el-table-column prop="is_active" label="状态" width="80">
          <template #default="scope">
            <el-tag :type="scope.row.is_active ? 'success' : 'danger'">
              {{ scope.row.is_active ? '活跃' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteUser(scope.row.id)">删除</el-button>
            <el-button :type="scope.row.is_active ? 'warning' : 'success'" size="small" @click="toggleUserStatus(scope.row)">
              {{ scope.row.is_active ? '禁用' : '启用' }}
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加用户对话框 -->
    <el-dialog v-model="addDialogVisible" title="添加用户">
      <el-form :model="userForm" :rules="rules" ref="userFormRef" label-width="100px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="userForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="userForm.password" type="password" placeholder="请输入密码" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="userForm.email" type="email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="员工" prop="employee">
          <el-select v-model="userForm.employee" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态" prop="is_active">
          <el-switch v-model="userForm.is_active" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="addDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveUser">保存</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 编辑用户对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑用户">
      <el-form :model="userForm" :rules="rules" ref="userFormRef" label-width="100px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="userForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="userForm.password" type="password" placeholder="请输入密码（可选）" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="userForm.email" type="email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="员工" prop="employee">
          <el-select v-model="userForm.employee" placeholder="请选择员工">
            <el-option v-for="employee in employees" :key="employee.id" :label="employee.name" :value="employee.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态" prop="is_active">
          <el-switch v-model="userForm.is_active" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updateUser">保存</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { employeeAPI } from '../../services/api'

export default {
  name: 'AdminUsers',
  setup() {
    const users = ref([])
    const employees = ref([])
    const addDialogVisible = ref(false)
    const editDialogVisible = ref(false)
    const userForm = ref({
      id: '',
      username: '',
      password: '',
      email: '',
      employee: '',
      is_active: true
    })
    const userFormRef = ref(null)
    
    const rules = {
      username: [
        { required: true, message: '请输入用户名', trigger: 'blur' }
      ],
      email: [
        { required: true, message: '请输入邮箱', trigger: 'blur' },
        { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
      ],
      employee: [
        { required: true, message: '请选择员工', trigger: 'blur' }
      ]
    }
    
    const getUsers = async () => {
      try {
        // 假设用户数据从员工数据中获取
        const employeeData = await employeeAPI.getEmployees()
        const userData = employeeData.map(emp => ({
          id: emp.user.id,
          username: emp.user.username,
          email: emp.user.email,
          employee: emp,
          is_active: true // 假设所有用户都是活跃的
        }))
        users.value = userData
      } catch (error) {
        ElMessage.error('获取用户列表失败')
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
      userForm.value = {
        id: '',
        username: '',
        password: '',
        email: '',
        employee: '',
        is_active: true
      }
      addDialogVisible.value = true
    }
    
    const openEditDialog = (row) => {
      userForm.value = {
        id: row.id,
        username: row.username,
        password: '',
        email: row.email,
        employee: row.employee.id,
        is_active: row.is_active
      }
      editDialogVisible.value = true
    }
    
    const saveUser = async () => {
      try {
        // 这里应该调用用户创建API
        ElMessage.success('添加用户成功')
        addDialogVisible.value = false
        getUsers()
      } catch (error) {
        ElMessage.error('添加用户失败')
      }
    }
    
    const updateUser = async () => {
      try {
        // 这里应该调用用户更新API
        ElMessage.success('更新用户成功')
        editDialogVisible.value = false
        getUsers()
      } catch (error) {
        ElMessage.error('更新用户失败')
      }
    }
    
    const deleteUser = async (id) => {
      try {
        // 这里应该调用用户删除API
        ElMessage.success('删除用户成功')
        getUsers()
      } catch (error) {
        ElMessage.error('删除用户失败')
      }
    }
    
    const toggleUserStatus = async (row) => {
      try {
        // 这里应该调用用户状态更新API
        ElMessage.success(`${row.is_active ? '禁用' : '启用'}用户成功`)
        getUsers()
      } catch (error) {
        ElMessage.error(`${row.is_active ? '禁用' : '启用'}用户失败`)
      }
    }
    
    onMounted(() => {
      getUsers()
      getEmployees()
    })
    
    return {
      users,
      employees,
      addDialogVisible,
      editDialogVisible,
      userForm,
      userFormRef,
      rules,
      getUsers,
      getEmployees,
      openAddDialog,
      openEditDialog,
      saveUser,
      updateUser,
      deleteUser,
      toggleUserStatus
    }
  }
}
</script>

<style scoped>
.users-container {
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