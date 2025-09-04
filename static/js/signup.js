$(document).ready(function () {
    var csrf_token = $("input[name=csrfmiddlewaretoken]").val();

    // OTP yuborish
    $("#send-otp-btn").click(function () {
        var phone = $("#phone").val();
        var role = $("#registerTab .nav-link.active").attr("id") === "customer-tab" ? "user" : "baker";

        $.post("/users/ajax/send-code/", {
            phone: phone,
            role: role,
            csrfmiddlewaretoken: csrf_token,
        }, function (data) {
            alert(data.message);
        });
    });

    // OTP tasdiqlash
    $("#registerModal form").submit(function (e) {
        e.preventDefault();

        var role = $("#registerTab .nav-link.active").attr("id") === "customer-tab" ? "user" : "baker";

        var payload = {
            code: $("#code").val(),
            first_name: $("#firstName").val() || $("#bakerFirstName").val(),
            last_name: $("#lastName").val() || $("#bakerLastName").val(),
            baker_name: $("#bakeryName").val(),
            region: $("#location").val(),
            district: $("#location0").val(),
            csrfmiddlewaretoken: csrf_token,
        };

        $.post("/users/ajax/verify-otp/", payload, function (data) {
            if (data.status === "ok") {
                if (data.role === "user") {
                    window.location.href = "/user/profile/";
                } else {
                    window.location.href = "/baker/profile/";
                }
            } else {
                alert(data.message);
            }
        });
    });
});
