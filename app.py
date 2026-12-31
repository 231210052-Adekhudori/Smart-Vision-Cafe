
from flask import Flask, render_template_string, jsonify
from database.connection import get_db_connection

app = Flask(__name__)


@app.route("/")
def index():
    total_meja = 0
    total_riwayat = 0
    status_koneksi = "Terputus"

    db = get_db_connection()

    if db and db.is_connected():
        status_koneksi = "Terhubung"

        try:
            cur = db.cursor()

            cur.execute("SELECT COUNT(*) FROM tables")
            total_meja = cur.fetchone()[0]

            cur.execute("SELECT COUNT(*) FROM detection_history")
            total_riwayat = cur.fetchone()[0]

            cur.close()

        except Exception as error:
            print(f"Kesalahan mengambil data: {error}")

        finally:
            db.close()

    return render_template_string("""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Smart Vision Cafe</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f1f5f9;
                margin: 0;
                padding: 30px;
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
                max-width: 500px;
                width: 100%;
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
            .stats {
                display: flex;
                gap: 15px;
                margin-top: 25px;
            }
            .stat {
                flex: 1;
                padding: 20px;
                background: #f8fafc;
                border-radius: 12px;
            }
            .number {
                font-size: 30px;
                font-weight: bold;
                color: #2563eb;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Smart Vision Cafe</h1>
            <p>Smart Table Monitoring System</p>

            <div class="status">
                Database: {{ status_koneksi }}
            </div>

            <div class="stats">
                <div class="stat">
                    <div class="number">{{ total_meja }}</div>
                    <p>Total Meja</p>
                </div>

                <div class="stat">
                    <div class="number">{{ total_riwayat }}</div>
                    <p>Riwayat Deteksi</p>
                </div>
            </div>

            <p>Prototype SVC berhasil dijalankan.</p>
        </div>
    </body>
    </html>
    """,
    total_meja=total_meja,
    total_riwayat=total_riwayat,
    status_koneksi=status_koneksi)

@app.route("/api/tables", methods=["GET"])
def get_tables():
    db = get_db_connection()

    if not db or not db.is_connected():
        return jsonify({
            "success": False,
            "message": "Koneksi database gagal"
        }), 500

    try:
        cur = db.cursor(dictionary=True)

        cur.execute("""
            SELECT id, table_code, table_name, area, status
            FROM tables
            ORDER BY id ASC
        """)

        tables = cur.fetchall()

        cur.close()

        return jsonify({
            "success": True,
            "total": len(tables),
            "data": tables
        })

    except Exception as error:
        print(f"API tables error: {error}")

        return jsonify({
            "success": False,
            "message": "Gagal mengambil data meja"
        }), 500

    finally:
        db.close()


@app.route("/api/detection-history", methods=["GET"])
def get_detection_history():
    db = get_db_connection()

    if not db or not db.is_connected():
        return jsonify({
            "success": False,
            "message": "Koneksi database gagal"
        }), 500

    try:
        cur = db.cursor(dictionary=True)

        cur.execute("""
            SELECT
                dh.id,
                t.table_code,
                t.table_name,
                dh.previous_status,
                dh.current_status,
                dh.confidence,
                dh.detected_at
            FROM detection_history AS dh
            LEFT JOIN tables AS t ON dh.table_id = t.id
            ORDER BY dh.detected_at DESC
        """)

        history = cur.fetchall()

        for item in history:
            if item["detected_at"]:
                item["detected_at"] = item["detected_at"].isoformat()

        cur.close()

        return jsonify({
            "success": True,
            "total": len(history),
            "data": history
        })

    except Exception as error:
        print(f"API detection history error: {error}")

        return jsonify({
            "success": False,
            "message": "Gagal mengambil riwayat deteksi"
        }), 500

    finally:
        db.close()

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
