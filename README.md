# 小律的像素小镇 🎮

一个基于 Next.js 的2D像素风格多人在线游戏，集成了AI对话系统，让玩家能够与智能NPC进行实时互动。

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Node](https://img.shields.io/badge/node-20+-green.svg)
![React](https://img.shields.io/badge/react-19-blue.svg)

## 🌟 项目特色

### 🎯 核心功能
- **多人实时游戏**: 基于WebSocket的实时多人在线游戏体验
- **AI智能NPC**: 42个独特的NPC角色，每个都有自己的性格和背景故事
- **智能对话系统**: 集成大语言模型，NPC能够进行智能对话回应
- **2D像素风格**: 经典的像素艺术风格游戏界面
- **实时聊天系统**: 支持全局聊天和个体对话记录
- **多平台控制**: 支持键盘和移动端触摸控制

### 🤖 NPC角色系统
游戏中包含42个精心设计的NPC角色，包括：
- **商人汤姆** - 和蔼可亲的商人
- **旅者莉莉** - 见多识广的旅行者
- **炼金术士梅林** - 神秘的魔药制造者
- **龙语者莎拉** - 能与龙交流的神秘人物
- **时空术士克劳德** - 研究时空奥秘的法师
- **占星师露娜** - 通过星象预测命运的学者
- 以及更多特色角色...

### 🎪 游戏机制
- **智能移动**: NPC会在地图上智能移动，避免与玩家重叠
- **交互范围**: 玩家可以与附近3格内的NPC进行对话
- **消息系统**: 支持全局消息广播和个体聊天记录
- **实时更新**: 所有玩家动作和对话实时同步

## 🏗️ 技术架构

### 前端技术栈
- **Next.js 15.0.2** - React全栈框架
- **React 19** - 用户界面库
- **TypeScript** - 类型安全的JavaScript
- **TailwindCSS** - 实用优先的CSS框架
- **Lucide React** - 现代图标库

### 后端技术栈
- **Node.js** - 服务器运行环境
- **Express.js** - Web应用框架
- **WebSocket (ws)** - 实时双向通信
- **UUID** - 唯一标识符生成

### AI集成
- **Python Flask** - AI服务后端
- **ZhipuAI API** - 大语言模型集成
- **GLM-4-Flash** - 智能对话模型

## 🚀 快速开始

### 环境要求
- Node.js 20+
- Python 3.8+
- npm 或 yarn

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/Ritori2022/my_2d_game.git
cd my_2d_game
```

2. **安装前端依赖**
```bash
cd pixel-game
npm install
```

3. **安装服务器依赖**
```bash
cd server
npm install
```

4. **配置AI服务**
```bash
# 安装Python依赖
pip install flask flask-cors zhipuai

# 配置API密钥
# 编辑 llm-backend.py，替换您的ZhipuAI API密钥
```

### 启动应用

1. **启动AI服务**
```bash
python llm-backend.py
```

2. **启动游戏服务器**
```bash
cd pixel-game
npm run start-dev
```

3. **访问游戏**
打开浏览器访问 `http://localhost:3000`

## 🎮 游戏操作

### 键盘控制
- **方向键** - 移动角色
- **Enter** - 开始/发送聊天消息
- **ESC** - 取消当前操作

### 移动端控制
- 使用屏幕右下角的方向按钮控制移动
- 点击聊天输入框进行对话

### 游戏界面
- **蓝色方块** - 你的角色
- **绿色方块** - 其他玩家
- **红色方块** - 普通NPC
- **黄色方块** - 可交互范围内的NPC

## 📁 项目结构

```
my_2d_game/
├── pixel-game/                 # 主游戏项目
│   ├── app/                    # Next.js应用目录
│   ├── components/             # React组件
│   │   ├── GridGame.tsx       # 主游戏组件
│   │   └── types.ts           # 类型定义
│   ├── server/                 # 游戏服务器
│   │   ├── server.ts          # WebSocket服务器
│   │   ├── npcConfig.ts       # NPC配置文件
│   │   └── chat.js            # AI聊天接口
│   ├── public/                 # 静态资源
│   └── package.json           # 项目配置
├── llm-backend.py             # AI服务后端
├── start_game.sh              # 游戏启动脚本
└── README.md                  # 项目文档
```

## 🔧 配置说明

### WebSocket服务器
默认运行在端口8081，支持：
- 玩家连接管理
- 实时位置同步
- 消息广播
- NPC状态更新

### AI服务配置
- API提供商：智谱AI (ZhipuAI)
- 模型：GLM-4-Flash
- 端口：5000

## 🎨 自定义功能

### 添加新NPC
1. 在 `server/npcConfig.ts` 中添加新的NPC配置
2. 定义角色的名字、描述、回应和独白
3. 重启服务器生效

### 修改游戏参数
- `GRID_SIZE`: 游戏地图大小 (默认30x30)
- `NPC_COUNT`: NPC数量 (默认20个)
- `INTERACTION_RANGE`: 交互范围 (默认3格)
- `MESSAGE_DURATION`: 消息显示时长 (默认4秒)

## 🐛 故障排除

### 常见问题

1. **WebSocket连接失败**
   - 检查服务器是否正常运行
   - 确认端口8081没有被占用

2. **AI回复异常**
   - 检查ZhipuAI API密钥是否正确
   - 确认Python服务正常运行

3. **页面无法加载**
   - 检查Next.js开发服务器状态
   - 确认端口3000可用

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 📄 开源协议

本项目基于 MIT 协议开源 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [Next.js](https://nextjs.org/) - React全栈框架
- [TailwindCSS](https://tailwindcss.com/) - CSS框架
- [ZhipuAI](https://open.bigmodel.cn/) - AI对话服务
- [Lucide React](https://lucide.dev/) - 图标库

## 📞 联系方式

- GitHub: [@Ritori2022](https://github.com/Ritori2022)
- 项目地址: [https://github.com/Ritori2022/my_2d_game](https://github.com/Ritori2022/my_2d_game)

---

⭐ 如果这个项目对你有帮助，请给个star支持一下！