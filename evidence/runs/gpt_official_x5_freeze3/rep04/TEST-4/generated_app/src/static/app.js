(() => {
    const input = document.getElementById('inputText');
    const display = document.getElementById('display');

    input.addEventListener('input', () => {
        display.textContent = input.value;
    });

    // Initialize display with any pre-filled text
    display.textContent = input.value;
})();
