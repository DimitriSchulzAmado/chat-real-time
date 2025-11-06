from flask import Flask, redirect, render_template, request, session, url_for
from flask_socketio import SocketIO, join_room, leave_room, send

from room_manager import room_manager
from routes.chat import chat_bp

app = Flask(__name__)
app.config["SECRET_KEY"] = "SECRET_KEY_WEBSOCKET"
socketio = SocketIO(app)

app.register_blueprint(chat_bp)


@app.route("/", methods=["POST", "GET"])
def home():
    session.clear()
    if request.method == "POST":
        name = request.form.get("name")
        code = request.form.get("code")
        join = request.form.get("join", False)
        create = request.form.get("create", False)

        if not name:
            return render_template(
                "home.html", error="Please enter a name.", code=code, name=name
            )

        if join and not code:
            return render_template(
                "home.html", error="Please enter a room code", code=code, name=name
            )

        room = code
        if create != False:
            room = room_manager.create_room()
            print(f"Room created with code: {room}")
        elif code not in room_manager.rooms:
            return render_template(
                "home.html", error="Room does not exist.", code=code, name=name
            )
        session["room"] = room
        session["name"] = name
        return redirect(url_for("chat_bp.room"))
    return render_template("home.html")


@socketio.on("connect")
def connect(auth):
    room = session.get("room")
    name = session.get("name")

    if not room and not name:
        return

    if room not in room_manager.rooms:
        leave_room(room)
        return

    join_room(room)
    send({"name": name, "message": "has entered the room"}, to=room)
    room_manager.rooms[room]["members"] += 1
    print(f"{name} has connected to room {room}")


@socketio.on("disconnect")
def disconnect():
    room = session.get("room")
    name = session.get("name")
    leave_room(room)

    rooms = room_manager.rooms
    if room in rooms:
        rooms[room]["members"] -= 1
        if rooms[room]["members"] <= 0:
            del rooms[room]

    send({"name": name, "message": "has left the room"}, to=room)
    print(f"{name} has disconnected from room {room}")


if __name__ == "__main__":
    socketio.run(app, debug=True)
