# Chat App

实时聊天应用，支持用户注册、登录、多房间实时聊天和消息历史记录。

## 功能特性

- 用户注册和登录（JWT认证）
- 多聊天房间支持
- WebSocket实时消息推送
- 消息历史记录
- 响应式界面设计

## 技术栈

### 后端
- FastAPI - Web框架
- WebSocket - 实时通信
- SQLAlchemy - ORM
- MySQL - 数据库
- JWT - 用户认证

### 前端
- Vue 3 - 前端框架
- Pinia - 状态管理
- Tailwind CSS - 样式框架
- Vite - 构建工具

## 安装

### 前置要求

- Python 3.9+
- Node.js 16+
- MySQL 5.7+

### 后端安装

```bash
cd backend
pip install -r requirements.txt
```

### 前端安装

```bash
cd frontend
npm install
```

## 配置

1. 复制环境变量示例文件：
```bash
cp backend/.env.example backend/.env
```

2. 编辑 `backend/.env` 文件，配置数据库连接和密钥：
```env
DATABASE_URL=mysql+pymysql://root:your-password@localhost/chat_app
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
UPLOAD_DIR=uploads
HOST=0.0.0.0
PORT=8000
```

3. 创建MySQL数据库：
```sql
CREATE DATABASE chat_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

4. 初始化数据库：
```bash
cd backend
python init_db.py
```

## 运行

### 启动后端服务

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端API文档访问：http://localhost:8000/docs

### 启动前端服务

```bash
cd frontend
npm run dev
```

前端访问地址：http://localhost:5173

## 使用说明

1. 访问前端应用
2. 点击"注册"创建新账号
3. 使用注册的账号登录
4. 进入聊天房间，开始实时聊天
5. 可以切换不同的聊天房间

## 项目结构



```
chat-app/
├── backend/              # 后端代码
│   ├── database/         # 数据库模型和配置
│   ├── routers/          # API路由
│   ├── tests/            # 测试代码
│   ├── main.py           # FastAPI应用入口
│   ├── init_db.py        # 数据库初始化
│   └── requirements.txt  # Python依赖
├── frontend/             # 前端代码
│   ├── src/
│   │   ├── components/    # Vue组件
│   │   ├── composables/   # 组合式函数
│   │   ├── stores/        # Pinia状态管理
│   │   └── main.js        # 应用入口
│   └── package.json      # Node依赖
└── docs/                 # 项目文档
```

## 测试

### 后端测试

```bash
cd backend
pytest
```

## 开发

- 后端开发服务器：`uvicorn backend.main:app --reload`
- 前端开发服务器：`cd frontend && npm run dev`
