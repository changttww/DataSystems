<template>
  <div class="app-container">
    <Header :showBackButton="true" :showYearSelector="true" />
    
    <!-- 内容 -->
    <main class="app-content pb-12">
      <div class="mt-8">
        <h1 class="text-2xl font-bold">学工活动分析</h1>
        <p class="text-gray-500 mt-2">展示学生活动参与、社团建设、志愿服务与素质拓展等关键指标</p>
      </div>

      <!-- KPI -->
      <section class="mt-6 grid grid-cols-1 md:grid-cols-4 gap-4">
        <div class="card">
          <h3 class="text-sm text-gray-500">活动总数</h3>
          <div class="text-2xl font-bold mt-1">156</div>
          <div class="text-xs text-primary mt-1 flex items-center">
            <iconify-icon icon="bi:arrow-up" width="14"></iconify-icon>
            <span class="ml-1">同比 +15.2%</span>
          </div>
        </div>
        <div class="card">
          <h3 class="text-sm text-gray-500">参与学生数</h3>
          <div class="text-2xl font-bold mt-1">1,642</div>
          <div class="text-xs text-primary mt-1 flex items-center">
            <iconify-icon icon="bi:arrow-up" width="14"></iconify-icon>
            <span class="ml-1">同比 +8.5%</span>
          </div>
        </div>
        <div class="card">
          <h3 class="text-sm text-gray-500">社团数量</h3>
          <div class="text-2xl font-bold mt-1">28</div>
          <div class="text-xs text-primary mt-1 flex items-center">
            <iconify-icon icon="bi:arrow-up" width="14"></iconify-icon>
            <span class="ml-1">新增 3 个</span>
          </div>
        </div>
        <div class="card">
          <h3 class="text-sm text-gray-500">志愿服务时长</h3>
          <div class="text-2xl font-bold mt-1">8,420</div>
          <div class="text-xs text-primary mt-1 flex items-center">
            <iconify-icon icon="bi:arrow-up" width="14"></iconify-icon>
            <span class="ml-1">同比 +22%</span>
          </div>
        </div>
      </section>

      <!-- Superset 嵌入式仪表板 -->
      <section class="mt-8">
        <div class="w-full">
          <div id="embedded-container" style="width: 100%; height: 80vh; border: 1px solid #e5e7eb; border-radius: 8px;">
            <!-- 仪表板内容将通过JavaScript动态插入到这里 -->
          </div>
        </div>
      </section>
    </main>

    <Footer pageTitle="学工活动" />
  </div>
</template>

<script>
import { onMounted } from 'vue'
import Header from '../components/Header.vue'
import Footer from '../components/Footer.vue'

export default {
  name: 'StudentActivities',
  components: {
    Header,
    Footer
  },
  setup() {
    /**
     * 获取访客令牌的异步函数
     * 向后端API发送请求，获取用于访问Superset仪表板的访客令牌
     * @returns {Promise<string>} 返回访客令牌字符串
     */
    async function fetchGuestToken() {
      try {
        // 向FastAPI后端发送GET请求获取访客令牌
        const response = await fetch('http://localhost:8000/fetchGuestToken');
        
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        // 解析JSON响应并提取token字段
        const data = await response.json();
        return data.token;
      } catch (error) {
        console.error('Error fetching guest token:', error);
        throw error;
      }
    }

    /**
     * 初始化Superset仪表板的异步函数
     * 配置并嵌入Superset仪表板到页面中
     */
    async function initDashboard() {
      // 检查Superset SDK是否已加载
      if (typeof window.supersetEmbeddedSdk === 'undefined') {
        console.error('Superset SDK not loaded');
        return;
      }

      try {
        // 使用Superset SDK嵌入仪表板
        const dashboard = await window.supersetEmbeddedSdk.embedDashboard({
          // 仪表板的唯一标识符UUID
          id: "a71a2248-0d26-4eaf-a7dd-38387c264ca8", 
          
          // Superset服务器的域名地址
          supersetDomain: "http://43.138.190.230:8088/",
          
          // 仪表板挂载点 - 获取页面中的容器元素
          mountPoint: document.getElementById("embedded-container"), 
          
          // 访客令牌获取函数 - SDK会调用此函数获取认证令牌
          fetchGuestToken: () => fetchGuestToken(),
          
          // 仪表板UI配置选项
          dashboardUiConfig: { 
            hideTitle: true,        // 隐藏仪表板标题
            filters: {
              expanded: true,     // 展开过滤器面板
            },
            // URL参数 - 可以传递给仪表板的自定义参数
            urlParams: {
              foo: 'value1',      // 示例参数1
              bar: 'value2',      // 示例参数2
              // 可以添加更多自定义参数...
            }
          },
          
          // iframe沙箱的额外权限设置
          // 允许顶级导航和弹窗逃逸沙箱限制
          iframeSandboxExtras: ['allow-top-navigation', 'allow-popups-to-escape-sandbox']
        });

        // 设置定时器，每秒调整iframe高度以适应内容
        setInterval(async () => {
          try {
            // 获取仪表板内容的实际尺寸
            const { width, height } = await dashboard.getScrollSize();
            
            // 找到嵌入容器中的iframe元素
            const iframe = document.querySelector('#embedded-container iframe');
            
            if (iframe) {
              // 动态调整iframe高度以匹配内容高度
              iframe.style.width = '100%';
              iframe.style.height = '80vh';
            }
          } catch (error) {
            console.error('Error adjusting iframe height:', error);
          }
        }, 1000); // 每1000毫秒(1秒)执行一次
      } catch (error) {
        console.error('Error initializing dashboard:', error);
      }
    }

    onMounted(() => {
      // 动态加载Superset SDK
      const script = document.createElement('script');
      script.src = 'https://unpkg.com/@superset-ui/embedded-sdk';
      script.onload = () => {
        // SDK加载完成后初始化仪表板
        initDashboard();
      };
      script.onerror = () => {
        console.error('Failed to load Superset SDK');
      };
      document.head.appendChild(script);
    })

    return {}
  }
}
</script>