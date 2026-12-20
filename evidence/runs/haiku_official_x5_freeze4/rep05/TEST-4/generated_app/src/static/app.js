(function() {
    let sessionId = localStorage.getItem('sessionId');
    
    async function initSession() {
        if (!sessionId) {
            const response = await fetch('/api/session', { method: 'POST' });
            const data = await response.json();
            sessionId = data.session_id;
            localStorage.setItem('sessionId', sessionId);
        }
        loadHistory();
    }
    
    function updateDisplay(text) {
        document.getElementById('displayArea').textContent = text;
    }
    
    async function submitText() {
        const input = document.getElementById('textInput');
        const content = input.value.trim();
        
        if (!content) return;
        
        try {
            const response = await fetch('/api/submit', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ session_id: sessionId, content: content })
            });
            
            if (response.ok) {
                input.value = '';
                updateDisplay('');
                loadHistory();
            }
        } catch (error) {
            console.error('Error submitting text:', error);
        }
    }
    
    async function loadHistory() {
        try {
            const response = await fetch(`/api/entries?session_id=${sessionId}`);
            const data = await response.json();
            const container = document.getElementById('historyContainer');
            container.innerHTML = '';
            
            if (data.entries && data.entries.length > 0) {
                data.entries.forEach(entry => {
                    const item = document.createElement('div');
                    item.className = 'history-item';
                    const date = new Date(entry.created_at);
                    const timeStr = date.toLocaleString();
                    item.innerHTML = `<div>${entry.content}</div><div class="history-timestamp">${timeStr}</div>`;
                    container.appendChild(item);
                });
            } else {
                container.innerHTML = '<div style="color: #999; text-align: center; padding: 20px;">No entries yet</div>';
            }
        } catch (error) {
            console.error('Error loading history:', error);
        }
    }
    
    document.addEventListener('DOMContentLoaded', function() {
        initSession();
        
        const input = document.getElementById('textInput');
        const submitBtn = document.getElementById('submitBtn');
        
        input.addEventListener('input', function() {
            updateDisplay(this.value);
        });
        
        submitBtn.addEventListener('click', submitText);
        
        input.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                submitText();
            }
        });
    });
})();
