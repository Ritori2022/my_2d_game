from flask import Flask, request, jsonify
from flask_cors import CORS
import time
from zhipuai import ZhipuAI

app = Flask(__name__)
CORS(app)  # 启用CORS以允许跨域请求

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        # 从请求中获取消息内容
        data = request.json
        message = data.get('message', '')
        
        # 请在这里填写您的ZhipuAI API密钥
        client = ZhipuAI(api_key="YOUR_ZHIPUAI_API_KEY_HERE")
        
        # 发送异步请求
        response = client.chat.asyncCompletions.create(
            model="glm-4-flash",
            messages=[
                {
                    "role": "user",
                    "content": message
                }
            ],
        )
        
        task_id = response.id
        task_status = ''
        get_cnt = 0
        
        # 轮询检查结果
        while task_status != 'SUCCESS' and task_status != 'FAILED' and get_cnt <= 40:
            result_response = client.chat.asyncCompletions.retrieve_completion_result(id=task_id)
            task_status = result_response.task_status
            
            if task_status == 'SUCCESS':
                return jsonify({
                    'status': 'success',
                    'data': result_response.choices[0].message.content
                })
            elif task_status == 'FAILED':
                return jsonify({
                    'status': 'error',
                    'message': '请求失败'
                }), 500
                
            time.sleep(2)
            get_cnt += 1
            
        return jsonify({
            'status': 'error',
            'message': '请求超时'
        }), 504
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)