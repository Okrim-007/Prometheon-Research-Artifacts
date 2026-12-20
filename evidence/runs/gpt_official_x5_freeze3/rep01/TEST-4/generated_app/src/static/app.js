window.addEventListener('DOMContentLoaded', () => {
    const inputField = document.getElementById('inputText');
    const displayArea = document.getElementById('displayText');

    inputField.addEventListener('input', () => {
        displayArea.textContent = inputField.value;
    });
});
