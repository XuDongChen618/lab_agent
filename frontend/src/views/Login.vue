<template>
  <div class="login-container">
    <div class="login-box">
      <h1 style="font-size: 28px">实验室预约系统</h1>
      <div style="margin-top: 5px; margin-bottom: 30px">基于Agent智能预约系统</div>

      <el-form :model="form" label-width="auto" style="max-width: 600px">
        <el-form-item label="账号">
          <el-input
            size="large"
            v-model="form.username"
            placeholder="请输入账号"
            prefix-icon="User"
          />
        </el-form-item>
        <el-form-item label="账号">
          <el-input
            type="password"
            size="large"
            v-model="form.password"
            placeholder="请输入密码"
            prefix-icon="Lock"
            show-password
          />
        </el-form-item>
        <div>
          <el-button type="primary" size="large" style="width: 100%">登录</el-button>
          <div style="text-align: right; margin-top: 20px">
            还没有账号？请<a style="color: var(--el-color-primary)" href="/register">注册</a>
          </div>
        </div>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { User, Lock } from '@element-plus/icons-vue'
import { el } from 'element-plus/es/locales.mjs'

const form = reactive({
  username: '',
  password: ''
})
</script>

<style scoped>
.login-box {
  width: 380px;
  border-radius: 8px;
  box-shadow: 0 8px 12px rgba(0, 0, 0, 0.1);
  padding: 30px;
  background-color: #fff;
  text-align: center;
  background-color: white;
}
.login-container {
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}
</style>
