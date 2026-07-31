const chatBox = document.getElementById("chat-box");
const questionInput = document.getElementById("question");

// Send message when Enter is pressed
questionInput.addEventListener("keypress", function (e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});

// -----------------------------
// Send Message
// -----------------------------
async function sendMessage() {

    const question = questionInput.value.trim();

    if (question === "") {
        return;
    }

    // Display user message
    chatBox.innerHTML += `
        <div class="user-message">
            ${escapeHtml(question)}
        </div>
    `;

    questionInput.value = "";

    scrollToBottom();

    // Show typing animation
    const loadingId = "loading-" + Date.now();

    chatBox.innerHTML += `
        <div class="bot-message" id="${loadingId}">
            <div class="typing">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;

    scrollToBottom();

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        document.getElementById(loadingId).remove();

        chatBox.innerHTML += `
            <div class="bot-message">
                ${formatAnswer(data.answer)}
            </div>
        `;

    }
    catch (error) {

        document.getElementById(loadingId).remove();

        chatBox.innerHTML += `
            <div class="bot-message">
                ❌ Error connecting to the server.
            </div>
        `;

        console.error(error);

    }

    scrollToBottom();
}

// -----------------------------
// Upload PDF
// -----------------------------
async function uploadPDF() {

    const fileInput = document.getElementById("pdfFile");

    if (fileInput.files.length === 0) {

        alert("Please choose a PDF first.");

        return;
    }

    const formData = new FormData();

    formData.append("file", fileInput.files[0]);

    try {

        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        alert(data.message);

        fileInput.value = "";

    }
    catch (error) {

        alert("Upload failed.");

        console.error(error);

    }

}

// -----------------------------
// Clear Chat
// -----------------------------
function clearChat() {

    chatBox.innerHTML = `

        <div class="bot-message">
            👋 Hello! Upload a PDF and ask me anything.
        </div>

    `;

}

// -----------------------------
// Scroll
// -----------------------------
function scrollToBottom() {

    chatBox.scrollTop = chatBox.scrollHeight;

}

// -----------------------------
// Escape HTML
// -----------------------------
function escapeHtml(text) {

    return text
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");

}

// -----------------------------
// Format Bot Response
// -----------------------------
function formatAnswer(text) {

    if (!text) return "";

    // Convert line breaks
    text = text.replace(/\n/g, "<br>");

    // Bold markdown
    text = text.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");

    // Bullet points
    text = text.replace(/^- (.*)$/gm, "• $1");

    return text;

}