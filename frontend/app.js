
console.log("Frontend is running!");

document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("form");

    if (!form) {
        console.error("Form not found!");
        return;
    }

    form.addEventListener("submit", async (event) => {
        event.preventDefault();

        const name = document.querySelector("#name").value;
        const message = document.querySelector("#message").value;

        try {
            const response = await fetch(
                "http://127.0.0.1:8000/personalize",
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

            const data = await response.json();

            document.querySelector("#result").textContent =
                data.personalized_message;

        } catch (error) {
            console.error("Connection error:", error);
        }
    });
});
