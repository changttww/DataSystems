<template>
  <header class="bg-white border-b border-gray-200 px-8 py-4 sticky top-0 z-10">
    <div class="flex justify-between items-center">
      <div class="flex items-center">
        <router-link 
          to="/" 
          class="text-xl font-bold text-primary flex items-center hover:text-green-700 transition-colors"
          :class="{ 'cursor-pointer': showBackButton }"
        >
          <!-- 中山大学软件工程学院logo -->
          <div class="flex items-center mr-4">
            <!-- 院徽图片 -->
            <img 
              src="@/assets/images/university-logo.png" 
              alt="中山大学软件工程学院院徽" 
              class="w-12 h-12 object-contain mr-2"
            />
            <!-- 学院名称 -->
            <div class="flex flex-col">
              <span class="text-lg font-bold text-primary leading-tight">中山大学软件工程学院数据中台</span>
              <span class="text-xs text-gray-500 leading-tight">SUN YAT-SEN UNIVERSITY SCHOOL OF SOFTWARE ENGINEERING</span>
            </div>
          </div>
          <div class="flex items-center">
            <iconify-icon 
              v-if="showBackButton" 
              icon="mdi:arrow-left" 
              class="mr-2 text-2xl"
            ></iconify-icon>
            <span v-if="showBackButton" class="text-sm">返回首页 | </span>
            
          </div>
        </router-link>
        <div v-if="showYearSelector" class="ml-8 flex items-center space-x-4">
          <select class="bg-gray-100 border-0 rounded px-3 py-1 text-sm">
            <option>2024学年</option>
            <option>2023学年</option>
          </select>
        </div>
      </div>
      <div class="flex items-center space-x-4">
        <button class="text-gray-500 hover:text-primary">
          <iconify-icon icon="clarity:notification-solid" width="20"></iconify-icon>
        </button>
        <div class="flex items-center">
          <div class="w-8 h-8 rounded-full bg-green-600 flex items-center justify-center text-white text-sm">
            管
          </div>
          <span class="ml-2 text-sm">管理员</span>
        </div>
      </div>
    </div>
  </header>
</template>

<script>
export default {
  name: 'Header',
  props: {
    showBackButton: {
      type: Boolean,
      default: false
    },
    showYearSelector: {
      type: Boolean,
      default: false
    }
  }
}
</script>