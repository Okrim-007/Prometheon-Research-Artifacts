(function() {
    let sessionId = null;
    const textInput = document.getElementById('textInput');
    const submitBtn = document.getElementById('submitBtn');
    const currentDisplay = document.getElementById('currentDisplay');
    const historyContainer = document.getElementById('historyContainer');
    
    function initSession() {
        let stored = localStorage.getItem('sessionId');
        if (stored) {
            sessionId = stored;
        } else {
            fetch('/api/session', { method: 'POST' })
                .then(r => r.json())
                .then(data => {
                    sessionId = data.session_id;
                    localStorage.setItem('sessionId', sessionId);
                    loadHistory();
                })
                .catch(err => console.error('Session init failed:', err));
            return;
        }
        loadHistory();
    }
    
    function loadHistory() {
        if (!sessionId) return;
        
        fetch(`/api/entries?session_id=${sessionId}`)
            .then(r => r.json())
            .then(data => {
                historyContainer.innerHTML = '';
                if (data.entries && data.entries.length > 0) {
                    data.entries.forEach(entry => {
                        const item = document.createElement('div');
                        item.className = 'history-item';
                        const date = new Date(entry.created_at);
                        const timeStr = date.toLocaleString();
                        item.innerHTML = `
                            <div class="history-item-text">${escapeHtml(entry.text_content)}</div>
                            <div class="history-item-time">${timeStr}</div>
                        `;
                        historyContainer.appendChild(item);
                    });
                }
            })
            .catch(err => console.error('Load history failed:', err));
    }
    
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    function submitText() {
        const text = textInput.value.trim();
        if (!text || !sessionId) return;
        
        fetch('/api/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: sessionId, text: text })
        })
        .then(r => r.json())
        .then(data => {
            currentDisplay.textContent = data.text;
            textInput.value = '';
            loadHistory();
        })
        .catch(err => console.error('Submit failed:', err));
    }
    
    textInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') submitText();
    });
    
    submitBtn.addEventListener('click', submitText);
    
    initSession();
})();
