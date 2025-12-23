# Mock phone OTP (replace with Twilio / AWS SNS)

PHONE_OTP = "123456"

def send_phone_otp(phone):
    print(f"[DEBUG] OTP sent to phone {phone}: {PHONE_OTP}")
    return PHONE_OTP

def verify_phone_otp(otp):
    return otp == PHONE_OTP