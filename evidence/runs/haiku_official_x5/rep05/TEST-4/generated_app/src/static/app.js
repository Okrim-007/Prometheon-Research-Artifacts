(function() {
    const textInput = document.getElementById('textInput');
    const submitBtn = document.getElementById('submitBtn');
    const entriesDisplay = document.getElementById('entriesDisplay');
    
    let sessionId = localStorage.getItem('sessionId');
    if (!sessionId) {
        sessionId = generateUUID();
        localStorage.setItem('sessionId', sessionId);
    }
    
    function generateUUID() {
        return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
            const r = Math.random() * 16 | 0;
            const v = c === 'x' ? r : (r & 0x3 | 0x8);
            return v.toString(16);
        });
    }
    
    function formatDate(isoString) {
        const date = new Date(isoString);
        return date.toLocaleString();
    }
    
    function loadEntries() {
        fetch(`/api/entries?session_id=${sessionId}`)
            .then(response => response.json())
            .then(data => {
                entriesDisplay.innerHTML = '';
                if (data.entries && data.entries.length > 0) {
                    data.entries.forEach(entry => {
                        const entryDiv = document.createElement('div');
                        entryDiv.className = 'entry';
                        entryDiv.innerHTML = `
                            <div class="entry-text">${escapeHtml(entry.text_content)}</div>
                            <div class="entry-time">${formatDate(entry.created_at)}</div>
                        `;
                        entriesDisplay.appendChild(entryDiv);
                    });
                }
            })
            .catch(error => console.error('Error loading entries:', error));
    }
    
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    submitBtn.addEventListener('click', function() {
        const text = textInput.value.trim();
        if (!text) {
            alert('Please enter some text');
            return;
        }
        
        fetch('/api/submit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                text: text,
                session_id: sessionId
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                textInput.value = '';
                loadEntries();
            } else {
                alert('Error: ' + (data.error || 'Unknown error'));
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Error submitting text');
        });
    });
    
    textInput.addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'Enter') {
            submitBtn.click();
        }
    });
    
    loadEntries();
    setInterval(loadEntries, 5000);
})();
