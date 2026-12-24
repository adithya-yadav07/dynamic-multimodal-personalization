
const form = document.getElementById("personalizeForm");

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const message = document.getElementById("message").value.trim();
    const result = document.getElementById("result");
    const button = form.querySelector("button");
    result.innerHTML = "";

    if (!name || !message) {
        result.innerText = "Please enter both your name and message.";
        return;
    }

    button.disabled = true;
    button.innerText = "Personalizing...";
    result.innerText = "Generating your personalized message...";

    try {
        const response = await fetch(
            "https://YOUR-RENDER-URL.onrender.com/personalize",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    name: name,
                    message: message
                })
            }
        );

        if (!response.ok) {
            throw new Error("API request failed");
        }

        const data = await response.json();
        result.innerHTML = `
            <h3>Personalized Result</h3>
            <p>${data.personalized_message}</p>
            <p>Generated successfully!</p>
        `;

    } catch (error) {
        result.innerText =
            "Unable to connect to API. Please check your backend.";
        console.error(error);

    } finally {
        button.disabled = false;
        button.innerText = "Personalize";
    }
});
