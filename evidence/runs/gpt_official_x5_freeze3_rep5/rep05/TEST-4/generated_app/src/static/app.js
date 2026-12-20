window.addEventListener('DOMContentLoaded', () => {
    const inputField = document.getElementById('inputField');
    const displayArea = document.getElementById('displayArea');

    inputField.addEventListener('input', () => {
        displayArea.textContent = inputField.value;
    });
});
