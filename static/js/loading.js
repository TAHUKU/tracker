function showLoading() {
    const btnText = document.getElementById("btnText");
    const spinner = document.getElementById("spinner");
    const submitBtn = document.getElementById("submitBtn");

    btnText.innerText = "Loading...";
    spinner.style.display = "inline-block";
    submitBtn.disabled = true;
}
