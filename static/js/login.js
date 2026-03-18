
document.querySelector("form").addEventListener("submit", function (e) {

    e.preventDefault();

    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    let savedData = JSON.parse(localStorage.getItem("studentData"));

    if (savedData && email === savedData.email && password === savedData.password) {

        // 🔥 THIS LINE IS MOST IMPORTANT
        localStorage.setItem("isLoggedIn", "true");

        alert("Login Successful!");
        window.location.href = "index.html";

    } else {
        alert("Invalid Email or Password");
    }
});


