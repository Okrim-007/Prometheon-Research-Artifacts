document.addEventListener('DOMContentLoaded', () => {
    const inputField = document.getElementById('inputField');
    const displayArea = document.getElementById('displayArea');

    // Function to send updated text to server
    function sendText(text) {
        fetch('/api/text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text })
        }).catch(err => {
            console.error('Failed to send text update:', err);
        });
    }

    // Update display area with current input
    function updateDisplay(text) {
        displayArea.textContent = text;
    }

    // On input event, update display and send to server
    inputField.addEventListener('input', (event) => {
        const text = event.target.value;
        updateDisplay(text);
        sendText(text);
    });

    // On page load, fetch current text from server and populate
    fetch('/api/text')
        .then(response => response.json())
        .then(data => {
            if (data.text !== undefined) {
                inputField.value = data.text;
                updateDisplay(data.text);
            }
        })
        .catch(err => {
            console.error('Failed to fetch initial text:', err);
        });
});
