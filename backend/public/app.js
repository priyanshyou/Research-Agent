document.addEventListener('DOMContentLoaded', () => {
    const searchBtn = document.getElementById('searchBtn');
    const queryInput = document.getElementById('queryInput');
    const loadingDiv = document.getElementById('loading');
    const resultsDiv = document.getElementById('results');

    async function performResearch() {
        const query = queryInput.value.trim();
        if (!query) return;

        // UI State Update
        resultsDiv.classList.add('hidden');
        loadingDiv.classList.remove('hidden');
        searchBtn.disabled = true;

        try {
            const response = await fetch('/api/research', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ query })
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || 'Failed to fetch research data');
            }

            const data = await response.json();
            
            // Render markdown using Marked.js
            resultsDiv.innerHTML = marked.parse(data.output);
            resultsDiv.classList.remove('hidden');

        } catch (error) {
            resultsDiv.innerHTML = `<div style="color: #ef4444; border: 1px solid #ef4444; padding: 1rem; border-radius: 8px;">
                <h3>Error</h3>
                <p>${error.message}</p>
                <p style="font-size: 0.9em; margin-top: 0.5rem; opacity: 0.8;">Make sure your backend is running and you have set up your LLM API keys.</p>
            </div>`;
            resultsDiv.classList.remove('hidden');
        } finally {
            loadingDiv.classList.add('hidden');
            searchBtn.disabled = false;
        }
    }

    searchBtn.addEventListener('click', performResearch);
    
    queryInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            performResearch();
        }
    });

    // Optional: focus input on load
    queryInput.focus();
});
