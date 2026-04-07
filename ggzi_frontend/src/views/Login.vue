<template>
  <div class="login-container">
    <el-card class="login-card">
      <template #header>
        <div class="card-header">
          <h2>工资管理系统</h2>
          <p>登录</p>
        </div>
      </template>
      <el-form :model="loginForm" :rules="rules" ref="loginFormRef" label-width="100px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="loginForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="loginForm.password" type="password" placeholder="请输入密码" />
        </el-form-item>
        <el-form-item>
          <el-switch v-model="loginForm.isAdmin" active-text="管理员登录" inactive-text="普通用户登录" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="login" style="width: 100%">登录</el-button>
        </el-form-item>
        <el-form-item>
          <el-link type="primary" @click="goToRegister">注册</el-link>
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
  name: 'Login',
  setup() {
    const loginForm = ref({
      username: '',
      password: '',
      isAdmin: false
    })
    
    const loginFormRef = ref(null)
    
    const rules = {
      username: [
        { required: true, message: '请输入用户名', trigger: 'blur' }
      ],
      password: [
        { required: true, message: '请输入密码', trigger: 'blur' }
      ]
    }
    
    const login = async () => {
      try {
        const { refresh, access, user } = await authAPI.login(loginForm.value)
        localStorage.setItem('token', access)
        localStorage.setItem('user', JSON.stringify(user))
        ElMessage.success('登录成功')
        // 根据 isAdmin 决定跳转到哪个页面
        if (loginForm.value.isAdmin) {
          window.location.href = '/admin/dashboard'
        } else {
          window.location.href = '/dashboard/employees'
        }
      } catch (error) {
        ElMessage.error('登录失败，请检查用户名和密码')
      }
    }
    
    return {
      loginForm,
      loginFormRef,
      rules,
      login
    }
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background-color: #f5f7fa;
}

.login-card {
  width: 400px;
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
