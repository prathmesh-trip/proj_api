import random

# In-memory OTP store (use Redis / DB in production)
OTP_STORE = {}

def send_email_otp(email):
    otp = str(random.randint(100000, 999999))
    OTP_STORE[email] = otp

    # Replace with real email service (SendGrid / SMTP)
    print(f"[DEBUG] OTP sent to {email}: {otp}")
    return otp

def verify_email_otp(email, otp):
    return OTP_STORE.get(email) == otp