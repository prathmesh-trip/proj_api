from firebase_admin import auth
from firebase_init import db

def email_exists(email):
    try:
        auth.get_user_by_email(email)
        return True
    except auth.UserNotFoundError:
        return False

def phone_exists(phone):
    users = db.collection("users").where("phone", "==", phone).limit(1).stream()
    return any(users)

def save_user_profile(id_token, name, phone):
    decoded = auth.verify_id_token(id_token)
    uid = decoded["uid"]
    email = decoded["email"]

    db.collection("users").document(uid).set({
        "uid": uid,
        "name": name,
        "email": email,
        "phone": phone
    })

    return uid