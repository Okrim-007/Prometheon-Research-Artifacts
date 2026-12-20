(function() {
    let sessionId = null;
    const textInput = document.getElementById('textInput');
    const submitBtn = document.getElementById('submitBtn');
    const displayArea = document.getElementById('displayArea');
    const historyContainer = document.getElementById('historyContainer');
    
    function initSession() {
        const stored = localStorage.getItem('sessionId');
        if (stored) {
            sessionId = stored;
            loadHistory();
        } else {
            fetch('/api/session', { method: 'POST' })
                .then(r => r.json())
                .then(data => {
                    sessionId = data.session_id;
                    localStorage.setItem('sessionId', sessionId);
                    loadHistory();
                })
                .catch(err => console.error('Session init failed:', err));
        }
    }
    
    function updateDisplay() {
        const text = textInput.value;
        displayArea.textContent = text || '(empty)';
    }
    
    function submitText() {
        const content = textInput.value.trim();
        if (!content || !sessionId) return;
        
        fetch('/api/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: sessionId, content: content })
        })
        .then(r => r.json())
        .then(data => {
            textInput.value = '';
            updateDisplay();
            loadHistory();
        })
        .catch(err => console.error('Submit failed:', err));
    }
    
    function loadHistory() {
        if (!sessionId) return;
        
        fetch(`/api/entries?session_id=${sessionId}`)
            .then(r => r.json())
            .then(data => {
                historyContainer.innerHTML = '';
                data.entries.forEach(entry => {
                    const item = document.createElement('div');
                    item.className = 'history-item';
                    const date = new Date(entry.created_at);
                    const timeStr = date.toLocaleString();
                    item.innerHTML = `
                        <div class="history-item-content">${escapeHtml(entry.content)}</div>
                        <div class="history-item-time">${timeStr}</div>
                    `;
                    historyContainer.appendChild(item);
                });
            })
            .catch(err => console.error('Load history failed:', err));
    }
    
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    textInput.addEventListener('input', updateDisplay);
    submitBtn.addEventListener('click', submitText);
    textInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') submitText();
    });
    
    initSession();
})();
