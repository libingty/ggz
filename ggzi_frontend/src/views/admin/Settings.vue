<template>
  <div class="settings-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>系统设置</h2>
        </div>
      </template>
      <el-tabs v-model="activeTab">
        <el-tab-pane label="基本设置" name="basic">
          <el-form :model="basicSettings" label-width="150px">
            <el-form-item label="系统名称">
              <el-input v-model="basicSettings.systemName" placeholder="请输入系统名称" />
            </el-form-item>
            <el-form-item label="系统版本">
              <el-input v-model="basicSettings.systemVersion" placeholder="请输入系统版本" />
            </el-form-item>
            <el-form-item label="系统描述">
              <el-input v-model="basicSettings.systemDescription" type="textarea" placeholder="请输入系统描述" />
            </el-form-item>
            <el-form-item label="管理员邮箱">
              <el-input v-model="basicSettings.adminEmail" type="email" placeholder="请输入管理员邮箱" />
            </el-form-item>
            <el-form-item label="系统状态">
              <el-switch v-model="basicSettings.systemStatus" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="saveBasicSettings">保存设置</el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>
        <el-tab-pane label="安全设置" name="security">
          <el-form :model="securitySettings" label-width="150px">
            <el-form-item label="密码长度">
              <el-input-number v-model="securitySettings.passwordLength" :min="6" :max="20" />
            </el-form-item>
            <el-form-item label="密码复杂度">
              <el-select v-model="securitySettings.passwordComplexity">
                <el-option label="简单" value="simple" />
                <el-option label="中等" value="medium" />
                <el-option label="复杂" value="complex" />
              </el-select>
            </el-form-item>
            <el-form-item label="登录失败次数限制">
              <el-input-number v-model="securitySettings.loginFailLimit" :min="1" :max="10" />
            </el-form-item>
            <el-form-item label="会话超时时间（分钟）">
              <el-input-number v-model="securitySettings.sessionTimeout" :min="5" :max="120" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="saveSecuritySettings">保存设置</el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>
        <el-tab-pane label="通知设置" name="notification">
          <el-form :model="notificationSettings" label-width="150px">
            <el-form-item label="邮件通知">
              <el-switch v-model="notificationSettings.emailNotification" />
            </el-form-item>
            <el-form-item label="短信通知">
              <el-switch v-model="notificationSettings.smsNotification" />
            </el-form-item>
            <el-form-item label="系统通知">
              <el-switch v-model="notificationSettings.systemNotification" />
            </el-form-item>
            <el-form-item label="邮件服务器地址">
              <el-input v-model="notificationSettings.emailServer" placeholder="请输入邮件服务器地址" />
            </el-form-item>
            <el-form-item label="邮件服务器端口">
              <el-input-number v-model="notificationSettings.emailPort" :min="1" :max="65535" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="saveNotificationSettings">保存设置</el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>
        <el-tab-pane label="数据备份" name="backup">
          <el-form label-width="150px">
            <el-form-item label="自动备份">
              <el-switch v-model="backupSettings.autoBackup" />
            </el-form-item>
            <el-form-item label="备份频率">
              <el-select v-model="backupSettings.backupFrequency">
                <el-option label="每天" value="daily" />
                <el-option label="每周" value="weekly" />
                <el-option label="每月" value="monthly" />
              </el-select>
            </el-form-item>
            <el-form-item label="备份保留天数">
              <el-input-number v-model="backupSettings.backupRetention" :min="1" :max="365" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="backupNow">立即备份</el-button>
              <el-button @click="restoreBackup">恢复备份</el-button>
            </el-form-item>
            <el-form-item>
              <el-table :data="backupHistory" style="width: 100%">
                <el-table-column prop="id" label="ID" width="80" />
                <el-table-column prop="backupTime" label="备份时间" width="180" />
                <el-table-column prop="backupSize" label="备份大小" width="100" />
                <el-table-column prop="status" label="状态" width="100">
                  <template #default="scope">
                    <el-tag :type="scope.row.status === 'success' ? 'success' : 'danger'">
                      {{ scope.row.status === 'success' ? '成功' : '失败' }}
                    </el-tag>
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="150">
                  <template #default="scope">
                    <el-button size="small" @click="downloadBackup(scope.row.id)">下载</el-button>
                    <el-button type="danger" size="small" @click="deleteBackup(scope.row.id)">删除</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-form-item>
          </el-form>
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'

export default {
  name: 'AdminSettings',
  setup() {
    const activeTab = ref('basic')
    
    // 基本设置
    const basicSettings = ref({
      systemName: '工资管理系统',
      systemVersion: '1.0.0',
      systemDescription: '基于B/S架构的工资管理系统',
      adminEmail: 'admin@example.com',
      systemStatus: true
    })
    
    // 安全设置
    const securitySettings = ref({
      passwordLength: 8,
      passwordComplexity: 'medium',
      loginFailLimit: 5,
      sessionTimeout: 30
    })
    
    // 通知设置
    const notificationSettings = ref({
      emailNotification: true,
      smsNotification: false,
      systemNotification: true,
      emailServer: 'smtp.example.com',
      emailPort: 587
    })
    
    // 备份设置
    const backupSettings = ref({
      autoBackup: true,
      backupFrequency: 'daily',
      backupRetention: 30
    })
    
    // 备份历史
    const backupHistory = ref([
      { id: 1, backupTime: '2023-12-01 12:00:00', backupSize: '10MB', status: 'success' },
      { id: 2, backupTime: '2023-11-30 12:00:00', backupSize: '9.5MB', status: 'success' },
      { id: 3, backupTime: '2023-11-29 12:00:00', backupSize: '9MB', status: 'success' }
    ])
    
    const saveBasicSettings = () => {
      ElMessage.success('基本设置保存成功')
    }
    
    const saveSecuritySettings = () => {
      ElMessage.success('安全设置保存成功')
    }
    
    const saveNotificationSettings = () => {
      ElMessage.success('通知设置保存成功')
    }
    
    const backupNow = () => {
      ElMessage.success('备份开始')
      // 模拟备份过程
      setTimeout(() => {
        ElMessage.success('备份成功')
        backupHistory.value.unshift({
          id: backupHistory.value.length + 1,
          backupTime: new Date().toLocaleString(),
          backupSize: '10MB',
          status: 'success'
        })
      }, 1000)
    }
    
    const restoreBackup = () => {
      ElMessage.success('恢复备份成功')
    }
    
    const downloadBackup = (id) => {
      ElMessage.success('下载备份文件')
    }
    
    const deleteBackup = (id) => {
      backupHistory.value = backupHistory.value.filter(item => item.id !== id)
      ElMessage.success('删除备份成功')
    }
    
    onMounted(() => {
      // 加载设置
    })
    
    return {
      activeTab,
      basicSettings,
      securitySettings,
      notificationSettings,
      backupSettings,
      backupHistory,
      saveBasicSettings,
      saveSecuritySettings,
      saveNotificationSettings,
      backupNow,
      restoreBackup,
      downloadBackup,
      deleteBackup
    }
  }
}
</script>

<style scoped>
.settings-container {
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
</style>