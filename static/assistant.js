const toggle = document.querySelector('.assistant-toggle');
const panel = document.querySelector('.assistant-panel');
const closeButton = document.querySelector('.assistant-close');
const form = document.querySelector('.assistant-form');
const input = document.querySelector('#assistant-input');
const messages = document.querySelector('.assistant-messages');

function setAssistant(open) {
    panel.hidden = !open;
    toggle.setAttribute('aria-expanded', String(open));
    if (open) input.focus();
}

toggle.addEventListener('click', () => setAssistant(panel.hidden));
closeButton.addEventListener('click', () => setAssistant(false));

document.querySelector('.assistant-open-from-main')?.addEventListener('click', () => {
    setAssistant(true);
    panel.scrollIntoView({behavior: 'smooth', block: 'nearest'});
});

form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const message = input.value.trim();
    if (!message) return;

    messages.insertAdjacentHTML('beforeend', `<p class="assistant-message assistant-user"></p>`);
    messages.lastElementChild.textContent = message;
    input.value = '';

    try {
        const response = await fetch('/api/asystent', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({message})
        });
        const data = await response.json();
        messages.insertAdjacentHTML('beforeend', '<p class="assistant-message assistant-bot"></p>');
        messages.lastElementChild.textContent = data.reply;
    } catch (_error) {
        messages.insertAdjacentHTML('beforeend', '<p class="assistant-message assistant-bot">Nie mogę teraz połączyć się z asystentem.</p>');
    }
    messages.scrollTop = messages.scrollHeight;
});
