# Git 交互式教程项目开发指令记录

## 初始需求指令

### 项目概述
创建一个基于 React + TypeScript + Vite 的 Git 交互式学习网站，帮助用户通过可视化和交互式的方式学习 Git 版本控制系统。

### 核心功能需求
1. **首页设计**
   - Hero 区域：产品介绍、开始学习按钮
   - Git 分支可视化动画展示
   - 学习路径展示（初级、中级、高级）

2. **教程目录页面**
   - 按 Pro Git 书籍结构组织章节
   - 章节进度跟踪
   - 难度标识和预估时间

3. **章节学习页面**
   - 内容展示区域
   - 交互式演示
   - 导航控制

4. **技术栈要求**
   - React 18 + TypeScript
   - Vite 构建工具
   - TailwindCSS 样式框架
   - React Router 路由管理
   - Framer Motion 动画库
   - Zustand 状态管理
   - Heroicons 图标库

## 后续修改指令记录

### 1. 跳转功能修改
- **指令**: 将 Home.tsx 页面中"开始学习"按钮的跳转目标从当前的中级章节（/chapter/4.1）修改为高级章节
- **实现**: 修改中级学习路径的跳转地址为 `/chapter/4.1`（第4章：服务器上的Git）

### 2. 锚点跳转功能实现
- **指令**: 将"开始学习"按钮的跳转目标从高级章节修改为教程目录页面的特定div元素
- **实现**: 
  - 修改 Home.tsx 中中级学习路径链接为 `/chapters#chapter-3`
  - 在 Chapters.tsx 中为每个章节添加对应的 `id` 属性
  - 添加 `useEffect` 处理页面加载时的锚点自动滚动功能

### 3. 高级路径锚点跳转
- **指令**: 将高级学习路径的"开始学习"按钮跳转目标修改为教程目录页面的特定div元素
- **实现**: 修改高级学习路径链接为 `/chapters#chapter-5`，确保第5章有正确的 `id` 属性

### 4. 章节默认展开
- **指令**: 将 Chapters.tsx 页面中的 div 元素默认全部展开显示
- **实现**: 将 `expandedChapters` 的初始状态从空数组更改为包含所有章节ID（1, 2, 3, 4, 5）的数组

### 5. 首页跳转优化
- **指令**: `a` 应该跳转并定位到 `div`
- **实现**: 
  - 修改 Home.tsx 中"开始学习"按钮链接为 `/chapters#chapter-1`
  - 统一 Chapters.tsx 中所有章节的 `id` 属性格式为 `chapter-{章节号}`

### 6. 删除实践练习链接
- **指令**: `div` `div` `div` `div` `div` 全部删除
- **实现**: 删除 Chapters.tsx 文件中所有章节的"开始实践练习"div元素

## 技术实现要点

### 1. 路由配置
- 使用 React Router 实现单页应用路由
- 支持锚点跳转和页面内定位

### 2. 状态管理
- 使用 Zustand 管理全局状态
- 包含用户状态、学习进度、章节数据等

### 3. 样式设计
- 基于 TailwindCSS 的响应式设计
- 支持桌面端、平板端和移动端
- 使用 Framer Motion 实现平滑动画

### 4. 交互功能
- 章节展开/折叠功能
- 平滑滚动和锚点定位
- 进度跟踪和书签功能

## 项目结构
```
src/
├── components/          # 公共组件
│   ├── Navbar.tsx      # 导航栏
│   ├── GitAnimation.tsx # Git动画组件
│   └── Empty.tsx       # 空状态组件
├── pages/              # 页面组件
│   ├── Home.tsx        # 首页
│   ├── Chapters.tsx    # 教程目录
│   ├── Chapter.tsx     # 章节学习
│   ├── Practice.tsx    # 实践练习
│   ├── Login.tsx       # 登录页面
│   ├── Register.tsx    # 注册页面
│   └── Profile.tsx     # 用户中心
├── store/              # 状态管理
│   └── useStore.ts     # Zustand store
├── hooks/              # 自定义钩子
│   └── useTheme.ts     # 主题钩子
└── lib/                # 工具函数
    └── utils.ts        # 通用工具
```

## 开发环境
- Node.js 环境
- pnpm 包管理器
- 开发服务器端口：3000
- 支持热重载和实时预览