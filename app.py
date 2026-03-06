from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json  # 자바가 보낸 데이터
    result = {"status": "success", "message": f"파이썬이 처리한 데이터: {data['text']}"}
    return jsonify(result)

@app.route('/')
def home():
    return "<h1>15773으로 들어와서 파이썬 5000이 응답함!</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) # 파이썬은 내부용 5000번 사용
