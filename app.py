# 导入FastAPI框架相关模块
from fastapi import FastAPI  # FastAPI主框架，用于创建高性能Web API
from fastapi.middleware.cors import CORSMiddleware  # CORS中间件，处理跨域请求
import requests  # HTTP请求库，用于向Superset API发送请求
import logging  # 日志记录模块
from datetime import datetime  # 时间处理模块

# 配置日志记录
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),  # 输出到文件
        logging.StreamHandler()  # 输出到控制台
    ]
)
logger = logging.getLogger(__name__)

# 创建FastAPI应用实例
app = FastAPI()

# 配置CORS中间件
# 允许跨域请求，使前端页面可以调用API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # 允许所有来源（生产环境建议限制具体域名）
    allow_credentials=True,     # 允许携带认证信息
    allow_methods=["*"],        # 允许所有HTTP方法
    allow_headers=["*"],        # 允许所有请求头
)

# Superset服务器地址配置
superset_domain = 'http://43.138.190.230:8088/'


# 获取访客令牌的API端点
@app.get("/fetchGuestToken")
def fetch_token():
    """
    获取Superset访客令牌的API端点
    
    功能流程：
    1. 使用管理员凭据获取访问令牌
    2. 使用访问令牌为指定用户创建访客令牌
    3. 返回访客令牌供前端使用
    
    返回：
    - JSON格式的访客令牌信息
    """
    logger.info("开始处理访客令牌请求")
    
    try:
        # 构建获取访客令牌的API URL
        url = f'{superset_domain}/api/v1/security/guest_token/'
        logger.info(f"构建访客令牌API URL: {url}")
        
        # 获取管理员访问令牌
        logger.info("开始获取管理员访问令牌")
        access_token, refresh_token = get_access_token()
        logger.info("成功获取管理员访问令牌")
        
        # 设置请求头，使用Bearer令牌认证
        headers = {"Authorization": f'Bearer {access_token}'}
        
        # 构建请求体
        body = {
            # 指定访客可访问的资源列表
            "resources": [
                {
                    "id": "cd10a185-af50-48e0-9a34-4166cb1d366b",  # 本科教务仪表盘ID
                    "type": "dashboard"  # 资源类型：仪表盘
                },
                {
                    "id": "17f2d59e-ada4-43af-b59c-5b6a19e4a00e",  # 研究生教务仪表盘ID
                    "type": "dashboard"  # 资源类型：仪表盘
                },
                {
                    "id": "b511de07-617b-4bad-91e1-07443ac8508b",  # 学术科研仪表盘ID
                    "type": "dashboard"  # 资源类型：仪表盘
                },
                {
                    "id": "a71a2248-0d26-4eaf-a7dd-38387c264ca8",  # 学工活动仪表盘ID
                    "type": "dashboard"  # 资源类型：仪表盘
                }
            ],
            # 行级安全规则（当前为空，不限制数据访问）
            "rls": [
            ],
            # 访客用户信息（用于审计和显示）
            "user": {
                "first_name": "admin",    # 用户名字
                "last_name": "user",      # 用户姓氏
                "username": "admin"       # 用户名
            }
        }
        
        logger.info(f"发送访客令牌请求到: {url}")
        logger.info(f"请求体包含仪表盘ID: {body['resources'][0]['id']}")
        
        # 发送POST请求获取访客令牌
        response = requests.post(url=url, json=body, headers=headers)
        
        logger.info(f"访客令牌请求响应状态码: {response.status_code}")
        
        if response.status_code == 200:
            logger.info("成功获取访客令牌")
            # 解析并返回令牌信息
            token = response.json()
            return token
        else:
            logger.error(f"获取访客令牌失败，状态码: {response.status_code}, 响应内容: {response.text}")
            return {"error": "获取访客令牌失败", "status_code": response.status_code}
            
    except Exception as e:
        logger.error(f"处理访客令牌请求时发生异常: {str(e)}")
        return {"error": "服务器内部错误", "message": str(e)}

def get_access_token():
    """
    获取Superset管理员访问令牌
    
    使用管理员凭据登录Superset，获取访问令牌和刷新令牌
    
    返回：
    - tuple: (access_token, refresh_token) 访问令牌和刷新令牌
    """
    logger.info("开始获取Superset管理员访问令牌")
    
    try:
        # 构建登录API URL
        url = f'{superset_domain}/api/v1/security/login'
        logger.info(f"构建登录API URL: {url}")
        
        # 登录请求体
        body = {
            "username": "admin",    # 管理员用户名
            "password": "admin",    # 管理员密码（生产环境应使用环境变量）
            "provider": "db",       # 认证提供者：数据库认证
            "refresh": True         # 同时获取刷新令牌
        }
        
        logger.info(f"发送登录请求到: {url}, 用户名: {body['username']}")
        
        # 发送登录请求
        response = requests.post(url=url, json=body)
        
        logger.info(f"登录请求响应状态码: {response.status_code}")
        
        if response.status_code == 200:
            # 解析响应获取令牌
            tokens = response.json()
            logger.info("成功获取访问令牌和刷新令牌")
            
            # 返回访问令牌和刷新令牌
            return tokens["access_token"], tokens["refresh_token"]
        else:
            logger.error(f"登录失败，状态码: {response.status_code}, 响应内容: {response.text}")
            raise Exception(f"登录失败，状态码: {response.status_code}")
            
    except Exception as e:
        logger.error(f"获取访问令牌时发生异常: {str(e)}")
        raise e