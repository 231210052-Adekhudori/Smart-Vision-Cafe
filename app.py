
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def index():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Smart Vision Café</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f1f5f9;
                margin: 0;
                padding: 0;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }
            .container {
                background: white;
                padding: 40px;
                border-radius: 15px;
                text-align: center;
                box-shadow: 0 5px 20px rgba(0,0,0,0.08);
                max-width: 450px;
            }
            h1 { color: #1e293b; }
            p { color: #64748b; }
            .status {
                display: inline-block;
                background: #dcfce7;
                color: #166534;
                padding: 10px 18px;
                border-radius: 20px;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Smart Vision Café</h1>
            <p>Smart Table Monitoring System</p>
            <div class="status">Backend Flask Aktif</div>
            <p>Prototype SVC berhasil dijalankan.</p>
        </div>
    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )