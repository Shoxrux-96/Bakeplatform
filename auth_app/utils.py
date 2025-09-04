import requests
from django.conf import settings

def send_sms_code(phone, code):
    """
    Eskiz API orqali SMS yuboradi.
    """
    url = "https://api.eskiz.uz/api/message/sms/send"
    headers = {"Authorization": f"Bearer {settings.ESKIZ_API_KEY}"}
    data = {
        "mobile_phone": phone,
        "message": f"Sizning tasdiqlash kodingiz: {code}",
        "from": settings.ESKIZ_SENDER
    }
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        return True
    return False
