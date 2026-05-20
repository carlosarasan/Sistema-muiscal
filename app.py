from flask import Flask, render_template, send_from_directory
from flask_socketio import SocketIO
import os
import socket

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_FOLDER = os.path.join(BASE_DIR, "audios")

app = Flask(__name__)
app.config["SECRET_KEY"] = "sistema-musical"

socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")


def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/audio/<path:filename>")
def audio(filename):
    return send_from_directory(AUDIO_FOLDER, filename)


@socketio.on("play_all")
def play_all():
    socketio.emit("start_music")


@socketio.on("pause_all")
def pause_all():
    socketio.emit("pause_music")


@socketio.on("stop_all")
def stop_all():
    socketio.emit("stop_music")


if __name__ == "__main__":
    ip = get_ip()

    print("\n====================================")
    print(" SISTEMA MUSICAL RODANDO")
    print("====================================")
    print(f"Pasta dos áudios: {AUDIO_FOLDER}")
    print(f"Acesse no notebook: http://localhost:5000")
    print(f"Acesse no celular:  http://{ip}:5000")
    print("====================================\n")

    socketio.run(
        app,
        host="0.0.0.0",
        port=5000,
        debug=True,
        allow_unsafe_werkzeug=True
    )