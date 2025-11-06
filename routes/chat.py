from flask import Blueprint, redirect, render_template, session, url_for

from room_manager import room_manager

chat_bp = Blueprint("chat_bp", __name__)


@chat_bp.route("/room")
def room():
    room_code = session.get("room")
    if (
        room_code is None
        or session.get("name") is None
        or room_code not in room_manager.rooms
    ):
        return redirect(url_for("home"))

    return render_template("room.html", room_code=room_code, name=session.get("name"))
