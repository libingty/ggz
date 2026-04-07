<template>
  <div class="admin-container">
    <el-container style="height: 100vh;">
      <el-aside width="200px" class="sidebar">
        <div class="logo">
          <h2>管理员后台</h2>
        </div>
        <el-menu
          :default-active="activeMenu"
          class="sidebar-menu"
          router
          background-color="#545c64"
          text-color="#fff"
          active-text-color="#ffd04b"
        >
          <el-menu-item index="/admin/dashboard">
            <span>系统概览</span>
          </el-menu-item>
          <el-menu-item index="/admin/users">
            <span>用户管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/employees">
            <span>员工管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/salary-structures">
            <span>工资结构管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/salary-calculations">
            <span>工资计算管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/attendances">
            <span>考勤管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/performances">
            <span>绩效管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/salary-slips">
            <span>工资条管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/settings">
            <span>系统设置</span>
          </el-menu-item>
          <el-menu-item @click="logout">
            <span>退出登录</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      <el-container>
        <el-header class="header">
          <div class="user-info">
            <span>{{ user.name || user.username }}</span>
            <span class="admin-tag">管理员</span>
          </div>
        </el-header>
        <el-main class="main-content">
          <router-view></router-view>
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { authAPI } from '../services/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Admin',
  components: {},
  setup() {
    const activeMenu = ref('/admin/dashboard')
    const user = ref(JSON.parse(localStorage.getItem('user') || '{}'))
    
    const logout = () => {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      window.location.href = '/'
    }
    
    onMounted(async () => {
      try {
        const { user: userInfo } = await authAPI.getUserInfo()
        user.value = userInfo
      } catch (error) {
        ElMessage.error('获取用户信息失败')
      }
    })
    
    return {
      activeMenu,
      user,
      logout
    }
  }
}
</script>

<style scoped>
.admin-container {
  height: 100vh;
  width: 100%;
}

.sidebar {
  background-color: #545c64;
  height: 100%;
}

.logo {
  text-align: center;
  padding: 20px 0;
  border-bottom: 1px solid #6c757d;
}

.logo h2 {
  color: #fff;
  margin: 0;
  font-size: 18px;
}

.sidebar-menu {
  margin-top: 20px;
}

.header {
  background-color: #fff;
  border-bottom: 1px solid #e6e6e6;
  display: flex;
  justify-content: flex-end;
  align-items: center;
  padding: 0 20px;
}

.user-info {
  font-size: 14px;
  color: #606266;
  display: flex;
  align-items: center;
  gap: 10px;
}

.admin-tag {
  background-color: #409EFF;
  color: #fff;
  padding: 2px 8px;
  border-radius: 10px;
  font-size: 12px;
}

.main-content {
  background-color: #f5f7fa;
  padding: 20px;
  overflow-y: auto;
}
</style>