window.addEventListener('DOMContentLoaded', () => {
    const inputField = document.getElementById('textInput');
    const displayArea = document.getElementById('displayArea');

    inputField.addEventListener('input', () => {
        displayArea.textContent = inputField.value;
    });
});
