from app.basemodel.shcemas import LoginRequest, SignInRequest
from app.db import getUser, save
from app.filepath import USERPATH
from app.services.emailService import send_new_device_alert
import threading

def login(request: LoginRequest):
    users = getUser()
    for key in users:
        if users[key]["email"] == request.email:
            if users[key]["password"] == request.password:
                if users[key]["status"]:
                    # ── Device detection ──────────────────────────────────────
                    if request.device_id:
                        stored_device = users[key].get("device_id")
                        if stored_device and stored_device != request.device_id:
                            # Login from a different device — send alert async
                            user_email = users[key]["email"]
                            user_name  = users[key].get("name", user_email)
                            threading.Thread(
                                target=send_new_device_alert,
                                args=(user_email, user_name, request.device_id),
                                daemon=True,
                            ).start()
                        # Always update to the latest device id
                        users[key]["device_id"] = request.device_id
                        save(users, USERPATH)
                    # ─────────────────────────────────────────────────────────
                    return "Login Success"
                else:
                    return "Account is not active"
            else:
                return "Incorrect Password"
    return "User not found"

def Signin(signin: SignInRequest):
    users = getUser()
    for key in users:
        if users[key]["email"] == signin.email:
            return "Email already exists"
    id = len(users) + 1
    signin["id"]["stats"] = True
    signin["id"]["borrow"] = []
    users[str(id)] = signin.dict()
    save(users, USERPATH)
    return "Successfully Signin!"
