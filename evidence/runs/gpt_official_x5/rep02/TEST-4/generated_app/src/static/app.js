(() => {
    const input = document.getElementById('textInput');
    const display = document.getElementById('displayArea');

    // Update display area with given text
    function updateDisplay(text) {
        display.textContent = text;
    }

    // Send text to server
    function sendText(text) {
        fetch('/text', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({text})
        }).catch(() => {
            // Ignore errors silently
        });
    }

    // On input event, update display and send to server
    input.addEventListener('input', (e) => {
        const text = e.target.value;
        updateDisplay(text);
        sendText(text);
    });

    // Poll server every 2 seconds to update display with latest text
    async function pollServer() {
        try {
            const response = await fetch('/text', {cache: 'no-store'});
            if (response.ok) {
                const data = await response.json();
                if (data.text !== input.value) {
                    input.value = data.text;
                    updateDisplay(data.text);
                }
            }
        } catch {
            // Ignore errors silently
        }
    }

    setInterval(pollServer, 2000);

    // Initial poll
    pollServer();
})();
