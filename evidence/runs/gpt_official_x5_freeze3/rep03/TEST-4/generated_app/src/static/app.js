window.addEventListener('DOMContentLoaded', () => {
    const inputField = document.getElementById('textInput');
    const displayArea = document.getElementById('displayText');

    inputField.addEventListener('input', () => {
        displayArea.textContent = inputField.value;
    });
});
