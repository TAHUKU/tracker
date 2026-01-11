const form = document.querySelector("form");
const resultBox = document.querySelector(".result");
const spinner = document.getElementById("spinner");
const btnText = document.getElementById("btnText");
const phoneInput = document.getElementById("phoneInput");
const inputMsg = document.getElementById("inputMsg");
const submitBtn = document.getElementById("submitBtn");

function isValidPhone(number) {
    // format internasional sederhana
    return /^\+\d{8,15}$/.test(number);
}

phoneInput.addEventListener("input", () => {
    const value = phoneInput.value.trim();

    if (isValidPhone(value)) {
        phoneInput.classList.remove("invalid");
        phoneInput.classList.add("valid");
        inputMsg.textContent = "Format nomor valid";
        inputMsg.className = "success";
        submitBtn.disabled = false;
    } else {
        phoneInput.classList.remove("valid");
        phoneInput.classList.add("invalid");
        inputMsg.textContent = "Gunakan format internasional, contoh +628123456789";
        inputMsg.className = "error";
        submitBtn.disabled = true;
    }
});

form.addEventListener("submit", async function (e) {
    e.preventDefault();

    submitBtn.disabled = true;
    const number = form.number.value;

    spinner.style.display = "inline-block";
    btnText.textContent = "Tracking...";
    resultBox.innerHTML = "";

    try {
        const response = await fetch("/track", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ number })
        });

        const data = await response.json();

        spinner.style.display = "none";
        btnText.textContent = "Track";

        if (data.error) {
            resultBox.innerHTML = `<p class="error">${data.error}</p>`;
            return;
        }

        resultBox.innerHTML = `
            ${data.is_foreign
                ? `<p class="warning">⚠️ Nomor luar negeri</p>`
                : `<p class="success">✔ Nomor Indonesia</p>`
            }
            <p><b>Negara:</b> ${data.country}</p>
            <p><b>Operator:</b> ${data.operator}</p>
            <p><b>Timezone:</b> ${data.timezone}</p>
        `;
    } catch (err) {
        spinner.style.display = "none";
        btnText.textContent = "Track";
        resultBox.innerHTML = `<p class="error">Server error</p>`;
    }
});
