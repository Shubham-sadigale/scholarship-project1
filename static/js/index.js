
document.addEventListener("DOMContentLoaded", function () {

    let applyBtn = document.getElementById("applyBtn");

    if (applyBtn) {
        applyBtn.addEventListener("click", function (e) {
            e.preventDefault();

            let isLoggedIn = localStorage.getItem("isLoggedIn");
            console.log("Apply clicked, login =", isLoggedIn);

            if (isLoggedIn === "true") {
                window.location.href = "student_application.html";
            } else {
                window.location.href = "login.html";
            }
        });
    }

});




