<template>
  <footer class="border-t border-gray-200 py-4 mt-12 px-8 text-center text-sm text-gray-500">
    © 2025 软件工程学院数据中台 · {{ pageTitle }}
  </footer>
</template>

<script>
export default {
  name: 'Footer',
  props: {
    pageTitle: {
      type: String,
      default: '首页'
    }
  }
}
</script>