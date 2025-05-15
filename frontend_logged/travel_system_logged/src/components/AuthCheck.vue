<template>
  <!-- 这是一个无渲染组件，只用于检查登录状态 -->
</template>

<script>
import { onMounted } from 'vue'
import { useStore } from 'vuex'

export default {
  name: 'AuthCheck',
  setup() {
    const store = useStore()

    onMounted(() => {
      // 在组件挂载时检查登录状态
      store.dispatch('checkAuth')
    })

    return {}
  }
}
</script>
