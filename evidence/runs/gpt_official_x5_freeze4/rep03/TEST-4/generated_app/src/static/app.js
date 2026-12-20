window.addEventListener('DOMContentLoaded', () => {
    const inputArea = document.getElementById('inputArea');
    const displayArea = document.getElementById('displayArea');

    inputArea.addEventListener('input', () => {
        displayArea.textContent = inputArea.value;
    });
});
