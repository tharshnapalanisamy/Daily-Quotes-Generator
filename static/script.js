
async function generateQuote() {

    const quoteElement = document.getElementById("quote");
    const authorElement = document.getElementById("author");

    quoteElement.textContent = "Loading...";
    authorElement.textContent = "";

    try {
        const response = await fetch("/generate");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        quoteElement.textContent = '"' + data.quote + '"';
        authorElement.textContent = "- " + data.author;

        // Refresh history automatically
        loadHistory();

    } catch (error) {
        quoteElement.textContent = error.message;
        authorElement.textContent = "";
    }
}


async function loadHistory() {

    const historyDiv = document.getElementById("history");

    historyDiv.innerHTML = "Loading history...";

    try {
        const response = await fetch("/history");
        const history = await response.json();

        historyDiv.innerHTML = "";

        if (history.length === 0) {
            historyDiv.textContent = "No quotes saved yet.";
            return;
        }

        history.forEach((item) => {

            const card = document.createElement("div");
            card.className = "history-item";

            const quoteText = document.createElement("p");
            quoteText.textContent = '"' + item.quote + '"';

            const authorText = document.createElement("strong");
            authorText.textContent = "- " + item.author;

            card.appendChild(quoteText);
            card.appendChild(authorText);

            historyDiv.appendChild(card);
        });

    } catch (error) {
        historyDiv.textContent = "Unable to load history.";
    }
}
