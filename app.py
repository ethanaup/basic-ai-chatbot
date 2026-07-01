from flask import Flask,request,jsonify,render_template
app=Flask(__name__)
@app.route('/')
def home():
    return '<h2>Basic AI Chatbot</h2><form method=post action=/chat><input name=msg><button>Send</button></form>'
@app.route('/chat',methods=['POST'])
def chat():
    msg=request.form.get('msg') or request.json.get('msg')
    return jsonify({'reply':'You said: '+msg})
app.run(debug=True)
