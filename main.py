from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>مرحباً بك! هذا موقعي الدائم الأول بالحساب العربي النظيف</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
  
