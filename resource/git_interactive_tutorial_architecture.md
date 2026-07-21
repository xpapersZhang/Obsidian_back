# Git 交互式学习教程网页 - 技术架构文档

## 1. 架构设计

```mermaid
graph TD
  A[用户浏览器] --> B[React 前端应用]
  B --> C[Supabase SDK]
  C --> D[Supabase 服务]
  B --> E[Git 模拟器 WebAssembly]
  B --> F[Monaco Editor]
  
  subgraph "前端层"
    B
    E
    F
  end
  
  subgraph "服务层 (Supabase 提供)"
    D
  end
```

## 2. 技术描述

* **前端**: React\@18 + TypeScript\@5 + Vite\@5 + TailwindCSS\@3

* **状态管理**: Zustand\@4 (轻量级状态管理)

* **UI组件**: Headless UI + Heroicons

* **代码编辑器**: Monaco Editor (VS Code 同款编辑器)

* **Git模拟**: isomorphic-git + BrowserFS (浏览器中运行Git)

* **动画**: Framer Motion\@10

* **后端服务**: Supabase (认证、数据库、存储)

## 3. 路由定义

| 路由            | 用途                  |
| ------------- | ------------------- |
| /             | 首页，展示产品介绍和学习路径导航    |
| /chapters     | 教程目录页，显示完整章节列表和学习进度 |
| /chapter/:id  | 章节学习页，展示具体教程内容和交互演示 |
| /practice/:id | 实践练习页，提供虚拟Git环境进行实操 |
| /profile      | 用户中心页，显示学习统计和成就系统   |
| /login        | 登录页面，支持邮箱和第三方登录     |
| /register     | 注册页面，用户账户创建         |

## 4. API定义

### 4.1 核心API

**用户认证相关**

```
POST /auth/v1/signup
```

请求:

| 参数名      | 参数类型   | 是否必需 | 描述     |
| -------- | ------ | ---- | ------ |
| email    | string | true | 用户邮箱地址 |
| password | string | true | 用户密码   |
| name     | string | true | 用户显示名称 |

响应:

| 参数名     | 参数类型   | 描述     |
| ------- | ------ | ------ |
| user    | object | 用户信息对象 |
| session | object | 会话令牌信息 |

**学习进度相关**

```
GET /rest/v1/user_progress
```

请求:

| 参数名      | 参数类型 | 是否必需 | 描述   |
| -------- | ---- | ---- | ---- |
| user\_id | uuid | true | 用户ID |

响应:

| 参数名                 | 参数类型   | 描述        |
| ------------------- | ------ | --------- |
| chapters\_completed | array  | 已完成章节列表   |
| current\_chapter    | string | 当前学习章节    |
| total\_time         | number | 总学习时长(分钟) |

**章节内容相关**

```
GET /rest/v1/chapters
```

响应:

| 参数名        | 参数类型   | 描述           |
| ---------- | ------ | ------------ |
| id         | string | 章节唯一标识       |
| title      | string | 章节标题         |
| content    | string | Markdown格式内容 |
| order      | number | 章节排序         |
| difficulty | string | 难度等级         |

## 5. 数据模型

### 5.1 数据模型定义

```mermaid
erDiagram
  USERS ||--o{ USER_PROGRESS : tracks
  USERS ||--o{ USER_ACHIEVEMENTS : earns
  CHAPTERS ||--o{ USER_PROGRESS : belongs_to
  CHAPTERS ||--o{ PRACTICE_SESSIONS : contains
  USERS ||--o{ PRACTICE_SESSIONS : participates
  
  USERS {
    uuid id PK
    string email
    string name
    string avatar_url
    timestamp created_at
    timestamp updated_at
  }
  
  CHAPTERS {
    string id PK
    string title
    text content
    integer order
    string difficulty
    json metadata
    timestamp created_at
  }
  
  USER_PROGRESS {
    uuid id PK
    uuid user_id FK
    string chapter_id FK
    boolean completed
    integer time_spent
    timestamp completed_at
    timestamp created_at
  }
  
  USER_ACHIEVEMENTS {
    uuid id PK
    uuid user_id FK
    string achievement_type
    json achievement_data
    timestamp earned_at
  }
  
  PRACTICE_SESSIONS {
    uuid id PK
    uuid user_id FK
    string chapter_id FK
    json commands_executed
    boolean success
    integer duration
    timestamp created_at
  }
```

### 5.2 数据定义语言

**用户表 (users)**

```sql
-- 用户表由 Supabase Auth 自动管理，扩展用户信息表
CREATE TABLE user_profiles (
  id UUID REFERENCES auth.users(id) PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  avatar_url TEXT,
  learning_streak INTEGER DEFAULT 0,
  total_time_spent INTEGER DEFAULT 0,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 启用行级安全策略
ALTER TABLE user_profiles ENABLE ROW LEVEL SECURITY;

-- 用户只能访问自己的资料
CREATE POLICY "Users can view own profile" ON user_profiles
  FOR SELECT USING (auth.uid() = id);

CREATE POLICY "Users can update own profile" ON user_profiles
  FOR UPDATE USING (auth.uid() = id);
```

**章节表 (chapters)**

```sql
CREATE TABLE chapters (
  id VARCHAR(50) PRIMARY KEY,
  title VARCHAR(200) NOT NULL,
  content TEXT NOT NULL,
  order_index INTEGER NOT NULL,
  difficulty VARCHAR(20) CHECK (difficulty IN ('beginner', 'intermediate', 'advanced')),
  estimated_time INTEGER DEFAULT 30,
  prerequisites TEXT[],
  metadata JSONB DEFAULT '{}',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 创建索引
CREATE INDEX idx_chapters_order ON chapters(order_index);
CREATE INDEX idx_chapters_difficulty ON chapters(difficulty);

-- 允许匿名用户读取章节内容
GRANT SELECT ON chapters TO anon;
GRANT SELECT ON chapters TO authenticated;
```

**学习进度表 (user\_progress)**

```sql
CREATE TABLE user_progress (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
  chapter_id VARCHAR(50) REFERENCES chapters(id) ON DELETE CASCADE,
  completed BOOLEAN DEFAULT FALSE,
  time_spent INTEGER DEFAULT 0,
  last_position INTEGER DEFAULT 0,
  completed_at TIMESTAMP WITH TIME ZONE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  UNIQUE(user_id, chapter_id)
);

-- 创建索引
CREATE INDEX idx_user_progress_user_id ON user_progress(user_id);
CREATE INDEX idx_user_progress_completed ON user_progress(completed);

-- 行级安全策略
ALTER TABLE user_progress ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can manage own progress" ON user_progress
  FOR ALL USING (auth.uid() = user_id);
```

**用户成就表 (user\_achievements)**

```sql
CREATE TABLE user_achievements (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
  achievement_type VARCHAR(50) NOT NULL,
  achievement_data JSONB DEFAULT '{}',
  earned_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 创建索引
CREATE INDEX idx_user_achievements_user_id ON user_achievements(user_id);
CREATE INDEX idx_user_achievements_type ON user_achievements(achievement_type);

-- 行级安全策略
ALTER TABLE user_achievements ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can view own achievements" ON user_achievements
  FOR SELECT USING (auth.uid() = user_id);

-- 初始化章节数据
INSERT INTO chapters (id, title, content, order_index, difficulty) VALUES
('getting-started', 'Git 入门基础', '# Git 入门基础\n\n学习版本控制的基本概念...', 1, 'beginner'),
('git-basics', 'Git 基础操作', '# Git 基础操作\n\n掌握 add、commit、push 等核心命令...', 2, 'beginner'),
('branching', 'Git 分支管理', '# Git 分支管理\n\n理解分支的概念和合并策略...', 3, 'intermediate');
```

