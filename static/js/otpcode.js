document.addEventListener("DOMContentLoaded", function() {
    const phoneInput = document.getElementById("phone");
    let otpSent = false;

    // Telefon raqami yozilganda avtomatik OTP yuborish
    phoneInput.addEventListener("blur", function() {
        const phone = phoneInput.value.trim();
        if (phone && !otpSent) {
            sendOTP(phone);
        }
    });

    function sendOTP(phone) {
        const role = "customer"; // tabga qarab o'zgartirilishi mumkin
        fetch("/api/auth/send-otp/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie('csrftoken')
            },
            body: JSON.stringify({ phone: phone, role: role })
        })
        .then(res => res.json())
        .then(data => {
            if (data.message) {
                otpSent = true;
                alert("Tasdiq kodi yuborildi!");
            } else {
                alert("Xatolik: " + data.error);
            }
        })
        .catch(err => console.error(err));
    }

    // Form yuborilganda OTP tekshirish va ro'yxatdan o'tkazish
    const signupForm = document.getElementById("signup-form");
    signupForm.addEventListener("submit", function(e) {
        e.preventDefault();

        const payload = {
            phone: document.getElementById("phone").value.trim(),
            otp: document.getElementById("code").value.trim(),
            first_name: document.getElementById("firstName").value.trim(),
            last_name: document.getElementById("lastName").value.trim(),
            role: "customer"
        };

        fetch("/api/auth/verify-otp/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie('csrftoken')
            },
            body: JSON.stringify(payload)
        })
        .then(res => res.json())
        .then(data => {
            if (data.message) {
                alert(data.message);
                window.location.href = "/"; // login sahifasiga yo'naltirish
            } else {
                alert("Xatolik: " + data.error);
            }
        })
        .catch(err => console.error(err));
    });

    // CSRF cookie olish funksiyasi
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== "") {
            const cookies = document.cookie.split(";");
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + "=")) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
});
