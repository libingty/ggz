<template>
  <div class="register-container">
    <el-card class="register-card">
      <template #header>
        <div class="card-header">
          <h2>工资管理系统</h2>
          <p>注册</p>
        </div>
      </template>
      <el-form :model="registerForm" :rules="rules" ref="registerFormRef" label-width="100px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="registerForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="registerForm.password" type="password" placeholder="请输入密码" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="registerForm.email" type="email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="员工编号" prop="employee_id">
          <el-input v-model="registerForm.employee_id" placeholder="请输入员工编号" />
        </el-form-item>
        <el-form-item label="姓名" prop="name">
          <el-input v-model="registerForm.name" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="性别" prop="gender">
          <el-radio-group v-model="registerForm.gender">
            <el-radio label="男">男</el-radio>
            <el-radio label="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="部门" prop="department">
          <el-input v-model="registerForm.department" placeholder="请输入部门" />
        </el-form-item>
        <el-form-item label="职位" prop="position">
          <el-input v-model="registerForm.position" placeholder="请输入职位" />
        </el-form-item>
        <el-form-item label="入职日期" prop="hire_date">
          <el-date-picker v-model="registerForm.hire_date" type="date" placeholder="请选择入职日期" style="width: 100%" />
        </el-form-item>
        <el-form-item label="电话" prop="phone">
          <el-input v-model="registerForm.phone" placeholder="请输入电话" />
        </el-form-item>
        <el-form-item label="地址" prop="address">
          <el-input v-model="registerForm.address" placeholder="请输入地址" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="register" style="width: 100%">注册</el-button>
        </el-form-item>
        <el-form-item>
          <el-link type="primary" href="/">登录</el-link>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script>
import { ref } from 'vue'
import { authAPI } from '../services/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Register',
  setup() {
    const registerForm = ref({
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
      address: ''
    })
    
    const registerFormRef = ref(null)
    
    const rules = {
      username: [
        { required: true, message: '请输入用户名', trigger: 'blur' },
        { min: 3, max: 20, message: '用户名长度应在3-20个字符之间', trigger: 'blur' },
        { pattern: /^[a-zA-Z0-9_]+$/, message: '用户名只能包含字母、数字和下划线', trigger: 'blur' }
      ],
      password: [
        { required: true, message: '请输入密码', trigger: 'blur' },
        { min: 8, message: '密码长度至少8个字符', trigger: 'blur' },
        { pattern: /^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@$!%*#?&]{8,}$/, message: '密码应包含至少一个字母和一个数字', trigger: 'blur' }
      ],
      email: [
        { required: true, message: '请输入邮箱', trigger: 'blur' },
        { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
      ],
      employee_id: [
        { required: true, message: '请输入员工编号', trigger: 'blur' },
        { pattern: /^\d+$/, message: '员工编号只能包含数字', trigger: 'blur' }
      ],
      name: [
        { required: true, message: '请输入姓名', trigger: 'blur' },
        { min: 2, max: 20, message: '姓名长度应在2-20个字符之间', trigger: 'blur' }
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
        { required: true, message: '请输入电话', trigger: 'blur' },
        { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号码格式', trigger: 'blur' }
      ],
      address: [
        { required: true, message: '请输入地址', trigger: 'blur' },
        { min: 5, message: '地址长度至少5个字符', trigger: 'blur' }
      ]
    }
    
    const register = async () => {
      try {
        // 验证表单
        const valid = await registerFormRef.value.validate()
        if (!valid) return
        
        // 格式化日期
        const formData = { ...registerForm.value }
        if (formData.hire_date) {
          formData.hire_date = formData.hire_date.toISOString().split('T')[0]
        }
        
        await authAPI.register(formData)
        ElMessage.success('注册成功，请登录')
        window.location.href = '/'
      } catch (error) {
        // 处理后端返回的错误
        if (error.response) {
          const { status, data } = error.response
          if (status === 400) {
            // 处理400错误，通常是表单验证错误
            if (data.error) {
              ElMessage.error(data.error)
            } else if (data.username) {
              ElMessage.error(data.username[0])
            } else if (data.email) {
              ElMessage.error(data.email[0])
            } else if (data.employee_id) {
              ElMessage.error(data.employee_id[0])
            } else {
              ElMessage.error('注册失败，请检查输入信息')
            }
          } else if (status === 409) {
            // 处理409错误，通常是用户名或邮箱已存在
            ElMessage.error('用户名或邮箱已存在')
          } else if (status === 500) {
            // 处理500错误，服务器内部错误
            ElMessage.error('服务器内部错误，请稍后重试')
          } else {
            ElMessage.error(`注册失败，错误码：${status}`)
          }
        } else if (error.request) {
          // 处理请求错误，如网络问题
          ElMessage.error('网络连接失败，请检查网络设置')
        } else {
          // 处理其他错误
          ElMessage.error('注册失败，请稍后重试')
        }
      }
    }
    
    return {
      registerForm,
      registerFormRef,
      rules,
      register
    }
  }
}
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f5f7fa;
  padding: 20px;
}

.register-card {
  width: 500px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.card-header {
  text-align: center;
}

.card-header h2 {
  margin: 0 0 10px 0;
  color: #409EFF;
}

.card-header p {
  margin: 0;
  color: #606266;
}
</style>
