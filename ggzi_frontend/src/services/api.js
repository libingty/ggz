import axios from 'axios'

// 创建axios实例
const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 10000
})

// 请求拦截器
api.interceptors.request.use(
  config => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    if (error.response && error.response.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/'
    }
    return Promise.reject(error)
  }
)

// 认证相关API
export const authAPI = {
  login: (data) => api.post('/login/', data),
  register: (data) => api.post('/register/', data),
  getUserInfo: () => api.get('/userinfo/')
}

// 员工相关API
export const employeeAPI = {
  getEmployees: () => api.get('/employees/'),
  getEmployee: (id) => api.get(`/employees/${id}/`),
  createEmployee: (data) => api.post('/employees/', data),
  updateEmployee: (id, data) => api.put(`/employees/${id}/`, data),
  deleteEmployee: (id) => api.delete(`/employees/${id}/`)
}

// 工资结构相关API
export const salaryStructureAPI = {
  getSalaryStructures: () => api.get('/salary-structures/'),
  getSalaryStructure: (id) => api.get(`/salary-structures/${id}/`),
  createSalaryStructure: (data) => api.post('/salary-structures/', data),
  updateSalaryStructure: (id, data) => api.put(`/salary-structures/${id}/`, data),
  deleteSalaryStructure: (id) => api.delete(`/salary-structures/${id}/`)
}

// 工资计算相关API
export const salaryCalculationAPI = {
  getSalaryCalculations: () => api.get('/salary-calculations/'),
  getSalaryCalculation: (id) => api.get(`/salary-calculations/${id}/`),
  createSalaryCalculation: (data) => api.post('/salary-calculations/', data),
  updateSalaryCalculation: (id, data) => api.put(`/salary-calculations/${id}/`, data),
  deleteSalaryCalculation: (id) => api.delete(`/salary-calculations/${id}/`),
  autoCalculate: (data) => api.post('/salary-auto-calculate/', data)
}

// 考勤相关API
export const attendanceAPI = {
  getAttendances: () => api.get('/attendances/'),
  getAttendance: (id) => api.get(`/attendances/${id}/`),
  createAttendance: (data) => api.post('/attendances/', data),
  updateAttendance: (id, data) => api.put(`/attendances/${id}/`, data),
  deleteAttendance: (id) => api.delete(`/attendances/${id}/`),
  getAttendanceStats: (params) => api.get('/attendance-stats/', { params })
}

// 绩效相关API
export const performanceAPI = {
  getPerformances: () => api.get('/performances/'),
  getPerformance: (id) => api.get(`/performances/${id}/`),
  createPerformance: (data) => api.post('/performances/', data),
  updatePerformance: (id, data) => api.put(`/performances/${id}/`, data),
  deletePerformance: (id) => api.delete(`/performances/${id}/`),
  getPerformanceStats: (params) => api.get('/performance-stats/', { params })
}

// 工资条相关API
export const salarySlipAPI = {
  getSalarySlips: () => api.get('/salary-slips/'),
  getSalarySlip: (id) => api.get(`/salary-slips/${id}/`),
  createSalarySlip: (data) => api.post('/salary-slips/', data),
  updateSalarySlip: (id, data) => api.put(`/salary-slips/${id}/`, data),
  deleteSalarySlip: (id) => api.delete(`/salary-slips/${id}/`),
  generateSalarySlip: (data) => api.post('/salary-slips/generate/', data),
  exportPDF: (id) => api.get(`/salary-slips/${id}/pdf/`, { responseType: 'blob' }),
  exportExcel: (params) => api.get('/salary-slips/excel/', { params, responseType: 'blob' })
}

export default api
