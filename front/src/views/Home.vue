<template>
  <div class="app-container">
    <Header />
    
    <!-- 主体内容 -->
    <main class="app-content pb-12">
      <div class="mt-8">
        <h2 class="text-2xl font-bold">学院概览</h2>
        <p class="text-gray-500 mt-2">综合展示学院本科、研究生、科研、师资等核心指标</p>
      </div>

      <!-- 顶部 KPI -->
      <section class="mt-6 grid grid-cols-1 md:grid-cols-4 gap-4">
        <div class="card">
          <h3 class="text-sm text-gray-500">在校学生总数</h3>
          <div class="text-2xl font-bold mt-1">2,192</div>
          <div class="text-xs text-primary mt-1 flex items-center">
            <iconify-icon icon="bi:arrow-up" width="14"></iconify-icon>
            <span class="ml-1">同比 +4.3%</span>
          </div>
        </div>
        <div class="card">
          <h3 class="text-sm text-gray-500">教师人数</h3>
          <div class="text-2xl font-bold mt-1">152</div>
          <div class="text-xs text-primary mt-1 flex items-center">
            <iconify-icon icon="bi:arrow-up" width="14"></iconify-icon>
            <span class="ml-1">新增 5 名</span>
          </div>
        </div>
        <div class="card">
          <h3 class="text-sm text-gray-500">科研项目</h3>
          <div class="text-2xl font-bold mt-1">76</div>
          <div class="text-xs text-primary mt-1 flex items-center">
            <iconify-icon icon="bi:arrow-up" width="14"></iconify-icon>
            <span class="ml-1">同比 +12%</span>
          </div>
        </div>
        <div class="card">
          <h3 class="text-sm text-gray-500">论文发表</h3>
          <div class="text-2xl font-bold mt-1">235</div>
          <div class="text-xs text-primary mt-1 flex items-center">
            <iconify-icon icon="bi:arrow-up" width="14"></iconify-icon>
            <span class="ml-1">同比 +9%</span>
          </div>
        </div>
      </section>

      <!-- 模块入口 -->
      <section class="mt-10">
        <h3 class="text-xl font-semibold mb-4">数据模块入口</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <router-link to="/undergraduate" class="card flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between">
                <h4 class="font-semibold text-lg">本科教务</h4>
                <iconify-icon icon="mdi:school" width="24" class="text-primary"></iconify-icon>
              </div>
              <p class="text-gray-500 text-sm mt-2">查看本科招生、课程与学生绩点等情况</p>
            </div>
            <div ref="chartUndergraduate" class="chart-container"></div>
          </router-link>

          <router-link to="/graduate" class="card flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between">
                <h4 class="font-semibold text-lg">研究生教务</h4>
                <iconify-icon icon="mdi:book-open-variant" width="24" class="text-primary"></iconify-icon>
              </div>
              <p class="text-gray-500 text-sm mt-2">分析硕博培养与导师结构分布</p>
            </div>
            <div ref="chartGraduate" class="chart-container"></div>
          </router-link>

          <router-link to="/research" class="card flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between">
                <h4 class="font-semibold text-lg">学术科研</h4>
                <iconify-icon icon="mdi:flask" width="24" class="text-primary"></iconify-icon>
              </div>
              <p class="text-gray-500 text-sm mt-2">展示科研经费、项目与论文产出情况</p>
            </div>
            <div ref="chartResearch" class="chart-container"></div>
          </router-link>

          <router-link to="/student-activities" class="card flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between">
                <h4 class="font-semibold text-lg">学工活动</h4>
                <iconify-icon icon="mdi:account-group" width="24" class="text-primary"></iconify-icon>
              </div>
              <p class="text-gray-500 text-sm mt-2">展示学生活动参与、社团建设与志愿服务情况</p>
            </div>
            <div ref="chartTeachers" class="chart-container"></div>
          </router-link>
        </div>
      </section>
    </main>

    <Footer pageTitle="首页" />
  </div>
</template>

<script>
import { onMounted, ref } from 'vue'
import * as echarts from 'echarts'
import Header from '../components/Header.vue'
import Footer from '../components/Footer.vue'

export default {
  name: 'Home',
  components: {
    Header,
    Footer
  },
  setup() {
    const chartUndergraduate = ref(null)
    const chartGraduate = ref(null)
    const chartResearch = ref(null)
    const chartTeachers = ref(null)

    onMounted(() => {
      // 本科生图表
      const ug = echarts.init(chartUndergraduate.value)
      ug.setOption({
        xAxis: { type: 'category', data: ['大一','大二','大三','大四'], show: false },
        yAxis: { type: 'value', show: false },
        series: [{ type: 'bar', data: [520,470,450,424], itemStyle: { color: '#1677ff' } }]
      })

      // 研究生图表
      const pg = echarts.init(chartGraduate.value)
      pg.setOption({
        series: [{
          type: 'pie',
          radius: ['45%','70%'],
          data: [
            { value: 242, name: '硕士' },
            { value: 86, name: '博士' }
          ],
          label: { show: false }
        }]
      })

      // 科研项目图表
      const rs = echarts.init(chartResearch.value)
      rs.setOption({
        xAxis: { type: 'category', data: ['国家','省部','横向','校级'], show: false },
        yAxis: { type: 'value', show: false },
        series: [{ type: 'bar', data: [24,32,18,8], itemStyle: { color: '#52c41a' } }]
      })

      // 师资队伍图表
      const tc = echarts.init(chartTeachers.value)
      tc.setOption({
        series: [{
          type: 'pie',
          radius: '70%',
          data: [
            { value: 28, name: '教授' },
            { value: 44, name: '副教授' },
            { value: 32, name: '讲师' },
            { value: 8, name: '助教' }
          ],
          label: { show: false }
        }]
      })

      // 响应式处理
      const handleResize = () => {
        ug.resize()
        pg.resize()
        rs.resize()
        tc.resize()
      }

      window.addEventListener('resize', handleResize)

      // 组件卸载时清理
      return () => {
        window.removeEventListener('resize', handleResize)
      }
    })

    return {
      chartUndergraduate,
      chartGraduate,
      chartResearch,
      chartTeachers
    }
  }
}
</script>