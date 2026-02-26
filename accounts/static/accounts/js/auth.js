function register() {
    const username = document.getElementById("reg_username").value;
    const password = document.getElementById("reg_password").value;

    axios.post("/api/register/", {
        username: username,
        password: password
    })
        .then(function (response) {
            alert("Registration successful!");
            window.location.href = "/login/";
        })
        .catch(function (error) {
            if (error.response && error.response.data.error) {
                document.getElementById("error").innerText =
                    error.response.data.error;
            } else {
                document.getElementById("error").innerText =
                    "Something went wrong";
            }
        });
}


function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    axios.post("/api/login/", {
        username: username,
        password: password
    })
        .then(function (response) {
            localStorage.setItem("access", response.data.access);
            localStorage.setItem("refresh", response.data.refresh);
            alert("Login successful!");
            window.location.href = "/forms-page/";
        })
        .catch(function (error) {
            document.getElementById("error").innerText =
                "Invalid username or password";
        });
}