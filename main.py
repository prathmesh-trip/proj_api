from firebase_auth import signup_email_password, login_email_password
from user_service import save_user_profile, email_exists, phone_exists
from otp_email import send_email_otp, verify_email_otp
from otp_phone import send_phone_otp, verify_phone_otp

# ---------- SIGNUP ----------
print("\n--- SIGNUP ---")
name = input("Name: ")
email = input("Email: ")
phone = input("Phone: ")
password = input("Password: ")

def signup_user(name, email, phone, password):
    if email_exists(email):
        return {"error": "Email already registered"}

    if phone_exists(phone):
        return {"error": "Phone number already registered"}

    resp = signup_email_password(email, password)

    if "error" in resp:
        return {"error": resp["error"]["message"]}

    save_user_profile(resp["idToken"], name, phone)

    return {"status": "Signup successful"}

signup_resp = signup_user(name, email, phone, password)

# ---------- LOGIN ----------
print("\n--- LOGIN ---")
print("Choose login method:")
print("1. Email + Password")
print("2. Email OTP")
print("3. Phone OTP")

choice = input("Choice: ")

if choice == "1":
    email = input("Email: ")
    password = input("Password: ")
    resp = login_email_password(email, password)
    if "error" in resp:
        print("Login failed:", resp["error"]["message"])
    else:
        print("Login successful")

elif choice == "2":
    email = input("Email: ")
    send_email_otp(email)
    otp = input("Enter OTP: ")
    if verify_email_otp(email, otp):
        print("OTP verified, login successful")
    else:
        print("Invalid OTP")

elif choice == "3":
    phone = input("Phone: ")
    send_phone_otp(phone)
    otp = input("Enter OTP: ")
    if verify_phone_otp(otp):
        print("OTP verified, login successful")
    else:
        print("Invalid OTP")