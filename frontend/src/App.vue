<script setup lang="ts">
import { el } from 'element-plus/es/locales.mjs'
</script>

<script setup></script>

<template>
  <h1>You did it!</h1>
  <p>
    Visit
    <a href="https://vuejs.org/" target="_blank" rel="noopener">vuejs.org</a> to read the
    documentation
  </p>
  <h1>正在敲代码</h1>
  <el-button type="primary">按钮</el-button>
  <div>
    <el-icon :size="40">
      <Edit />
    </el-icon>
  </div>
</template>

<style scoped></style>
