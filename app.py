from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Flask Docker App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background-color: #f0f4f8;
            }
            .card {
                background: white;
                padding: 2rem 3rem;
                border-radius: 12px;
                box-shadow: 0 4px 16px rgba(0,0,0,0.1);
                text-align: center;
            }
            h1 { color: #2d3748; }
            p  { color: #718096; }
            a  { color: #4299e1; text-decoration: none; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Flask Docker App</h1>
            <p>Aplicacion containerizada con Docker y servida con Gunicorn.</p>
            <p>
                <a href="/api/health">/api/health</a> &nbsp;|&nbsp;
                <a href="/api/info">/api/info</a>
            </p>
        </div>
    </body>
    </html>
    """

@app.route("/api/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/api/info")
def info():
    return jsonify({
        "app": "flask-docker-app",
        "version": "1.0.0",
        "python_version": "3.11",
        "server": "gunicorn",
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
