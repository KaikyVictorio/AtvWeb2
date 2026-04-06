from flask import Flask, request, jsonify
import socket

app = Flask(__name__)

@app.route('/mult')
def mult():
    op1 = float(request.args.get('op1', 0))
    op2 = float(request.args.get('op2', 0))
    
    result = op1 * op2
    
    return jsonify({
        "resultado": result,
        "container": socket.gethostname()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)