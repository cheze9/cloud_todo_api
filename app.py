from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "API Infrastruktur Awan",
        "status": "aktif"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route('/todos')
def todos():
    data = [
        {
            "id": 1,
            "task": "Belajar Flask"
        },
        {
            "id": 2,
            "task": "Deploy ke Railway"
        }
    ]

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)