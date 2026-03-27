from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello World"

@app.route('/order', methods=['GET', 'POST'])
def create_order():
    
    # 👉 If GET request (browser)
    if request.method == 'GET':
        return jsonify({
            "message": "Use POST method to create order",
            "example": {
                "product": "mobile",
                "amount": 500
            }
        })

    # 👉 If POST request
    data = request.json

    order_id = str(uuid.uuid4())
    product = data.get('product')
    amount = data.get('amount')

    return jsonify({
        "message": "Order created successfully",
        "order_id": order_id,
        "product": product,
        "amount": amount
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
