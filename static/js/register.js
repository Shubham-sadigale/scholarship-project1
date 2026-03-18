

document.querySelector("form").addEventListener("submit", function (e) {
    e.preventDefault();

    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    let student = {
        email: email,
        password: password
    };

    // save data
    localStorage.setItem("studentData", JSON.stringify(student));

    alert("Registration Successful!");
    window.location.href = "login.html";
});

