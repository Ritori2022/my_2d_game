#!/bin/bash

# 游戏启动脚本示例
# 请根据您的具体需求修改以下配置

echo "启动小律的像素小镇..."

# 启动AI后端服务
echo "启动AI服务..."
python3 llm-backend.py &
AI_PID=$!

# 等待AI服务启动
sleep 3

# 启动游戏服务器
echo "启动游戏服务器..."
cd pixel-game && npm run start-dev &
GAME_PID=$!

# 如果您需要使用ngrok进行内网穿透，请取消注释下面的行并填写您的authtoken
# ngrok http --url=YOUR_NGROK_URL 3000 --authtoken YOUR_NGROK_TOKEN &
# NGROK_PID=$!

echo "所有服务已启动!"
echo "AI服务PID: $AI_PID"
echo "游戏服务PID: $GAME_PID"
# echo "Ngrok PID: $NGROK_PID"

# 等待用户输入来停止服务
read -p "按任意键停止所有服务..." -n1 -s

echo "正在停止服务..."
kill $AI_PID 2>/dev/null
kill $GAME_PID 2>/dev/null
# kill $NGROK_PID 2>/dev/null

echo "服务已停止"