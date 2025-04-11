<template>
  <el-dialog
    v-model="dialogVisible"
    title="登录/注册"
    width="400px"
    :close-on-click-modal="false"
  >
    <el-tabs v-model="activeTab">
      <el-tab-pane label="登录" name="login">
        <el-form 
          :model="loginForm" 
          :rules="loginRules"
          ref="loginFormRef"
          label-width="80px"
          @submit.prevent
        >
          <el-form-item label="邮箱" prop="email">
            <el-input v-model="loginForm.email" placeholder="请输入邮箱"></el-input>
          </el-form-item>
          <el-form-item label="密码" prop="password">
            <el-input v-model="loginForm.password" type="password" placeholder="请输入密码"></el-input>
          </el-form-item>
          <el-form-item>
            <el-button 
              type="primary" 
              @click="handleLogin" 
              style="width: 100%"
              :disabled="!isLoginFormValid">登录</el-button>
<!-- 登陆匹配 -->


          </el-form-item>
        </el-form>
      </el-tab-pane>
      <el-tab-pane label="注册" name="register">
        <el-form 
          :model="registerForm" 
          :rules="registerRules"
          ref="registerFormRef"
          label-width="80px"
          @submit.prevent>
          <el-form-item label="用户名" prop="username">
            <el-input v-model="registerForm.username" placeholder="请输入用户名"></el-input>
          </el-form-item>
          <el-form-item label="密码" prop="password">
            <el-input v-model="registerForm.password" type="password" placeholder="请输入密码"></el-input>
          </el-form-item>
          <el-form-item label="确认密码" prop="confirmPassword">
            <el-input v-model="registerForm.confirmPassword" type="password" placeholder="请再次输入密码"></el-input>
          </el-form-item>
          <el-form-item label="邮箱" prop="email">
            <el-input v-model="registerForm.email" placeholder="请输入邮箱"></el-input>
          </el-form-item>
          <el-form-item>
            <el-button 
              type="primary" 
              @click="handleRegister" 
              style="width: 100%"
              :disabled="!isRegisterFormValid"
            >注册</el-button>
          </el-form-item>
        </el-form>
      </el-tab-pane>
    </el-tabs>
  </el-dialog>
</template>

<script setup>
import { ref, computed, watch, defineEmits } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { validateLogin, registerUser } from '@/mock/userData'

const router = useRouter()
const dialogVisible = ref(false)
const activeTab = ref('login')

// 定义事件
const emit = defineEmits(['login-success'])

// 表单引用
const loginFormRef = ref(null)
const registerFormRef = ref(null)

// 登录表单数据
const loginForm = ref({
  email: '',
  password: ''
})

// 注册表单数据
const registerForm = ref({
  username: '',
  password: '',
  confirmPassword: '',
  email: ''
})

// 登录表单验证规则
const loginRules = {
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度应在6-20个字符之间', trigger: 'blur' }
  ]
}

// 注册表单验证规则
const registerRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度应在3-20个字符之间', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度应在6-20个字符之间', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请再次输入密码', trigger: 'blur' },
    { 
      validator: (rule, value, callback) => {
        if (value !== registerForm.value.password) {
          callback(new Error('两次输入的密码不一致'));
        } else {
          callback();
        }
      }, 
      trigger: 'blur' 
    }
  ],
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ]
}

// 计算属性：登录表单是否有效
const isLoginFormValid = computed(() => {
  return loginForm.value.email && loginForm.value.password;
})

// 计算属性：注册表单是否有效
const isRegisterFormValid = computed(() => {
  return registerForm.value.username && 
         registerForm.value.password && 
         registerForm.value.confirmPassword && 
         registerForm.value.email &&
         registerForm.value.password === registerForm.value.confirmPassword;
})

// 监听确认密码变化，实时验证
watch(() => registerForm.value.password, () => {
  if (registerFormRef.value) {
    registerFormRef.value.validateField('confirmPassword');
  }
})

// 监听确认密码变化，实时验证
watch(() => registerForm.value.confirmPassword, () => {
  if (registerFormRef.value) {
    registerFormRef.value.validateField('confirmPassword');
  }
})

 
const handleLogin = async () => {
  if (!loginFormRef.value) return
  
  await loginFormRef.value.validate(async (valid) => {
    if (valid) {
      try {
        const result = validateLogin(loginForm.value.email, loginForm.value.password)
        if (result.success) {
          // 保存用户信息到 localStorage
          const userData = {
            id: result.user.id,
            username: result.user.username,
            email: result.user.email,
            avatar: result.user.avatar || null // 确保未上传头像时为 null
          }
          
          localStorage.setItem('currentUser', JSON.stringify(userData))
          console.log('登录成功，保存用户信息:', userData)
          
          ElMessage.success('登录成功')
          emit('login-success', result.user)
          dialogVisible.value = false
          router.push('/home')
        } else {
          ElMessage.error(result.message || '登录失败')
        }
      } catch (error) {
        console.error('登录出错:', error)
        ElMessage.error('登录过程中发生错误')
      }
    } else {
      ElMessage.warning('请填写完整的登录信息')
      return false
    }
  })
}

const handleRegister = () => {
  if (!registerFormRef.value) return;
  
  registerFormRef.value.validate((valid) => {
    if (valid) {
      // 使用模拟数据注册
      const result = registerUser({
        username: registerForm.value.username,
        password: registerForm.value.password,
        email: registerForm.value.email
      })
      
      if (result.success) {
        // 注册成功，保存用户信息到 localStorage
        const userData = {
          id: result.user.id,
          username: result.user.username,
          email: result.user.email,
          avatar: result.user.avatar || null // 确保未上传头像时为 null
        }
        
        localStorage.setItem('currentUser', JSON.stringify(userData))
        console.log('注册成功，保存用户信息:', userData)
        
        // 触发登录成功事件
        emit('login-success', result.user)
        dialogVisible.value = false
        ElMessage.success('注册成功')
        router.push('/home')
      } else {
        // 注册失败
        ElMessage.error(result.message)
      }
    } else {
      ElMessage.warning('请填写完整的注册信息')
      return false
    }
  })
}

// 使用 defineExpose 暴露方法给父组件
/* eslint-disable-next-line no-undef */
defineExpose({
  show: () => {
    dialogVisible.value = true;
  },
  activeTab
})
</script>

<style scoped>
.el-dialog {
  border-radius: 8px;
}

.el-form-item {
  margin-bottom: 20px;
}
</style> 