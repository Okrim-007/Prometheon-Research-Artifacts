const input = document.getElementById('userInput');
const display = document.getElementById('displayArea');

input.addEventListener('input', () => {
    display.textContent = input.value;
});
