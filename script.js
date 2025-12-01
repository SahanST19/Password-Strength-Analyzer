document.addEventListener('DOMContentLoaded', () => {
    const passwordInput = document.getElementById('passwordInput');
    const resultsContainer = document.getElementById('results');
    const entropyValue = document.getElementById('entropyValue');
    const weaknessesList = document.getElementById('weaknessesList');
    const suggestionsList = document.getElementById('suggestionsList');
    const scoreCircle = document.querySelector('.circle');
    const scoreText = document.querySelector('.percentage');
    const scoreSection = document.querySelector('.score-section');
    const togglePasswordBtn = document.getElementById('togglePassword');
    const copyPasswordBtn = document.getElementById('copyPassword');

    let debounceTimer;

    // Toggle Password Visibility
    togglePasswordBtn.addEventListener('click', () => {
        const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
        passwordInput.setAttribute('type', type);

        // Update Icon
        if (type === 'text') {
            togglePasswordBtn.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-eye-off"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"></path><line x1="1" y1="1" x2="23" y2="23"></line></svg>';
        } else {
            togglePasswordBtn.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-eye"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>';
        }
    });

    // Copy to Clipboard
    copyPasswordBtn.addEventListener('click', () => {
        const password = passwordInput.value;
        if (password) {
            navigator.clipboard.writeText(password).then(() => {
                // Visual feedback
                const originalIcon = copyPasswordBtn.innerHTML;
                copyPasswordBtn.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="var(--success-color)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-check"><polyline points="20 6 9 17 4 12"></polyline></svg>';
                setTimeout(() => {
                    copyPasswordBtn.innerHTML = originalIcon;
                }, 2000);
            });
        }
    });

    passwordInput.addEventListener('input', (e) => {
        clearTimeout(debounceTimer);
        const password = e.target.value;

        if (password.length === 0) {
            resultsContainer.classList.remove('visible');
            setTimeout(() => resultsContainer.classList.add('hidden'), 500);
            return;
        }

        debounceTimer = setTimeout(() => {
            analyzePassword(password);
        }, 300);
    });

    async function analyzePassword(password) {
        try {
            const response = await fetch('/api/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ password }),
            });

            const data = await response.json();
            updateUI(data);
        } catch (error) {
            console.error('Error analyzing password:', error);
        }
    }

    function updateUI(data) {
        resultsContainer.classList.remove('hidden');
        // Force reflow
        void resultsContainer.offsetWidth;
        resultsContainer.classList.add('visible');

        // Update Score
        const score = data.score;
        scoreText.textContent = score;
        const dashArray = `${score}, 100`;
        scoreCircle.setAttribute('stroke-dasharray', dashArray);

        scoreSection.classList.remove('score-low', 'score-medium', 'score-high');
        if (score < 50) {
            scoreSection.classList.add('score-low');
        } else if (score < 80) {
            scoreSection.classList.add('score-medium');
        } else {
            scoreSection.classList.add('score-high');
        }

        // Update Entropy
        entropyValue.textContent = `${data.entropy} bits`;

        // Update Weaknesses
        weaknessesList.innerHTML = '';
        if (data.weaknesses.length === 0) {
            const li = document.createElement('li');
            li.textContent = "None detected";
            weaknessesList.appendChild(li);
        } else {
            data.weaknesses.forEach(weakness => {
                const li = document.createElement('li');
                li.textContent = weakness;
                weaknessesList.appendChild(li);
            });
        }

        // Update Suggestions
        suggestionsList.innerHTML = '';
        if (data.suggestions.length === 0) {
            const li = document.createElement('li');
            li.textContent = "Great password!";
            suggestionsList.appendChild(li);
        } else {
            data.suggestions.forEach(suggestion => {
                const li = document.createElement('li');
                li.textContent = suggestion;
                suggestionsList.appendChild(li);
            });
        }
    }
});
