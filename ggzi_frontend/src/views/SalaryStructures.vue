<template>
  <div class="salary-structures-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <h2>工资结构管理</h2>
          <el-button type="primary" @click="openAddDialog">添加工资结构</el-button>
        </div>
      </template>
      <el-table :data="salaryStructures" style="width: 100%">
        <el-table-column prop="name" label="工资结构名称" width="150" />
        <el-table-column prop="basic_salary" label="基本工资" width="120" />
        <el-table-column prop="allowance" label="津贴" width="100" />
        <el-table-column prop="bonus" label="奖金" width="100" />
        <el-table-column prop="tax_rate" label="税率(%)" width="100" />
        <el-table-column prop="social_security_rate" label="社保费率(%)" width="120" />
        <el-table-column prop="housing_fund_rate" label="公积金费率(%)" width="120" />
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteSalaryStructure(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加工资结构对话框 -->
    <el-dialog v-model="addDialogVisible" title="添加工资结构">
      <el-form :model="salaryStructureForm" :rules="rules" ref="salaryStructureFormRef" label-width="120px">
        <el-form-item label="工资结构名称" prop="name">
          <el-input v-model="salaryStructureForm.name" placeholder="请输入工资结构名称" />
        </el-form-item>
        <el-form-item label="基本工资" prop="basic_salary">
          <el-input v-model.number="salaryStructureForm.basic_salary" type="number" placeholder="请输入基本工资" />
        </el-form-item>
        <el-form-item label="津贴" prop="allowance">
          <el-input v-model.number="salaryStructureForm.allowance" type="number" placeholder="请输入津贴" />
        </el-form-item>
        <el-form-item label="奖金" prop="bonus">
          <el-input v-model.number="salaryStructureForm.bonus" type="number" placeholder="请输入奖金" />
        </el-form-item>
        <el-form-item label="税率(%)" prop="tax_rate">
          <el-input v-model.number="salaryStructureForm.tax_rate" type="number" placeholder="请输入税率" />
        </el-form-item>
        <el-form-item label="社保费率(%)" prop="social_security_rate">
          <el-input v-model.number="salaryStructureForm.social_security_rate" type="number" placeholder="请输入社保费率" />
        </el-form-item>
        <el-form-item label="公积金费率(%)" prop="housing_fund_rate">
          <el-input v-model.number="salaryStructureForm.housing_fund_rate" type="number" placeholder="请输入公积金费率" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="addDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveSalaryStructure">保存</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 编辑工资结构对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑工资结构">
      <el-form :model="salaryStructureForm" :rules="rules" ref="salaryStructureFormRef" label-width="120px">
        <el-form-item label="工资结构名称" prop="name">
          <el-input v-model="salaryStructureForm.name" placeholder="请输入工资结构名称" />
        </el-form-item>
        <el-form-item label="基本工资" prop="basic_salary">
          <el-input v-model.number="salaryStructureForm.basic_salary" type="number" placeholder="请输入基本工资" />
        </el-form-item>
        <el-form-item label="津贴" prop="allowance">
          <el-input v-model.number="salaryStructureForm.allowance" type="number" placeholder="请输入津贴" />
        </el-form-item>
        <el-form-item label="奖金" prop="bonus">
          <el-input v-model.number="salaryStructureForm.bonus" type="number" placeholder="请输入奖金" />
        </el-form-item>
        <el-form-item label="税率(%)" prop="tax_rate">
          <el-input v-model.number="salaryStructureForm.tax_rate" type="number" placeholder="请输入税率" />
        </el-form-item>
        <el-form-item label="社保费率(%)" prop="social_security_rate">
          <el-input v-model.number="salaryStructureForm.social_security_rate" type="number" placeholder="请输入社保费率" />
        </el-form-item>
        <el-form-item label="公积金费率(%)" prop="housing_fund_rate">
          <el-input v-model.number="salaryStructureForm.housing_fund_rate" type="number" placeholder="请输入公积金费率" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updateSalaryStructure">保存</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { salaryStructureAPI } from '../services/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'SalaryStructures',
  setup() {
    const salaryStructures = ref([])
    const addDialogVisible = ref(false)
    const editDialogVisible = ref(false)
    const salaryStructureForm = ref({
      id: '',
      name: '',
      basic_salary: 0,
      allowance: 0,
      bonus: 0,
      tax_rate: 0,
      social_security_rate: 0,
      housing_fund_rate: 0
    })
    const salaryStructureFormRef = ref(null)
    
    const rules = {
      name: [
        { required: true, message: '请输入工资结构名称', trigger: 'blur' }
      ],
      basic_salary: [
        { required: true, message: '请输入基本工资', trigger: 'blur' }
      ],
      tax_rate: [
        { required: true, message: '请输入税率', trigger: 'blur' }
      ],
      social_security_rate: [
        { required: true, message: '请输入社保费率', trigger: 'blur' }
      ],
      housing_fund_rate: [
        { required: true, message: '请输入公积金费率', trigger: 'blur' }
      ]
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
      salaryStructureForm.value = {
        id: '',
        name: '',
        basic_salary: 0,
        allowance: 0,
        bonus: 0,
        tax_rate: 0,
        social_security_rate: 0,
        housing_fund_rate: 0
      }
      addDialogVisible.value = true
    }
    
    const openEditDialog = (row) => {
      salaryStructureForm.value = {
        id: row.id,
        name: row.name,
        basic_salary: row.basic_salary,
        allowance: row.allowance,
        bonus: row.bonus,
        tax_rate: row.tax_rate,
        social_security_rate: row.social_security_rate,
        housing_fund_rate: row.housing_fund_rate
      }
      editDialogVisible.value = true
    }
    
    const saveSalaryStructure = async () => {
      try {
        await salaryStructureAPI.createSalaryStructure(salaryStructureForm.value)
        ElMessage.success('添加工资结构成功')
        addDialogVisible.value = false
        getSalaryStructures()
      } catch (error) {
        ElMessage.error('添加工资结构失败')
      }
    }
    
    const updateSalaryStructure = async () => {
      try {
        await salaryStructureAPI.updateSalaryStructure(salaryStructureForm.value.id, salaryStructureForm.value)
        ElMessage.success('更新工资结构成功')
        editDialogVisible.value = false
        getSalaryStructures()
      } catch (error) {
        ElMessage.error('更新工资结构失败')
      }
    }
    
    const deleteSalaryStructure = async (id) => {
      try {
        await salaryStructureAPI.deleteSalaryStructure(id)
        ElMessage.success('删除工资结构成功')
        getSalaryStructures()
      } catch (error) {
        ElMessage.error('删除工资结构失败')
      }
    }
    
    onMounted(() => {
      getSalaryStructures()
    })
    
    return {
      salaryStructures,
      addDialogVisible,
      editDialogVisible,
      salaryStructureForm,
      salaryStructureFormRef,
      rules,
      getSalaryStructures,
      openAddDialog,
      openEditDialog,
      saveSalaryStructure,
      updateSalaryStructure,
      deleteSalaryStructure
    }
  }
}
</script>

<style scoped>
.salary-structures-container {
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
