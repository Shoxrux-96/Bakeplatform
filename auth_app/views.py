import random
from django.shortcuts import render
from django.contrib.auth import login
from django.contrib.auth import get_user_model
from django.core.cache import cache
from rest_framework.views import APIView
from rest_framework.response import Response
from users.serializers import UserSerializer
from .utils import send_sms_code  # Eskiz API bilan ishlaydigan funksiya

User = get_user_model()


# --- HTML sahifalar ---
def index(request):
    return render(request, "index.html")

def signup_page(request):
    return render(request, "signup.html")

def login_page(request):
    return render(request, "login.html")


# --- API: OTP yaratish va yuborish ---
class SendOTPView(APIView):
    """
    Telefon raqamga OTP yuborish
    """
    def post(self, request):
        phone = request.data.get("phone")
        role = request.data.get("role")  # customer yoki baker

        if not phone or not role:
            return Response({"error": "Telefon va rol kerak"}, status=400)

        otp_code = random.randint(100000, 999999)  # 6 xonali kod
        cache.set(f"otp_{phone}", otp_code, timeout=120)  # 2 daqiqa

        # Eskiz API orqali SMS yuborish
        sent = send_sms_code(phone, otp_code)
        if not sent:
            return Response({"error": "SMS yuborilmadi"}, status=500)

        return Response({"message": "Kod yuborildi", "expires_in": 120})


# --- API: OTP tekshirish va user yaratish/login ---
class VerifyOTPView(APIView):
    """
    Telefon raqam va OTP orqali login yoki ro'yxatdan o'tish
    """
    def post(self, request):
        phone = request.data.get("phone")
        otp = request.data.get("otp")
        role = request.data.get("role")
        first_name = request.data.get("first_name", "")
        last_name = request.data.get("last_name", "")
        baker_name = request.data.get("baker_name", "")
        region = request.data.get("region", "")
        district = request.data.get("district", "")

        if not phone or not otp or not role:
            return Response({"error": "Telefon, kod va rol kerak"}, status=400)

        saved_otp = cache.get(f"otp_{phone}")
        if not saved_otp or str(saved_otp) != str(otp):
            return Response({"error": "Kod noto'g'ri yoki muddati tugagan"}, status=400)

        # User yaratish yoki olish
        user, created = User.objects.get_or_create(phone=phone)
        user.role = role
        user.first_name = first_name
        user.last_name = last_name
        if role == "baker":
            user.baker_name = baker_name
            user.region = region
            user.district = district
        user.save()

        login(request, user)
        return Response({"message": "Tizimga kirdingiz", "user": UserSerializer(user).data})
