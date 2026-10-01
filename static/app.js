const chatForm = document.querySelector('#chat-form');
const questionInput = document.querySelector('#question');
const chatLog = document.querySelector('#chat-log');
const submitButton = chatForm.querySelector('button[type="submit"]');
const history = [];

function addBubble(text, type) {
  const bubble = document.createElement('div');
  bubble.className = `bubble ${type}`;
  bubble.textContent = text;
  chatLog.appendChild(bubble);
  chatLog.scrollTop = chatLog.scrollHeight;
}

chatForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const question = questionInput.value.trim();
  if (!question) return;
  addBubble(question, 'user');
  history.push({role: 'user', content: question});
  questionInput.value = '';
  submitButton.disabled = true;
  submitButton.textContent = 'Thinking…';
  try {
    const response = await fetch('/api/chat', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({message: question, history: history.slice(0, -1)})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Unable to get a response.');
    addBubble(data.response, 'assistant');
    history.push({role: 'assistant', content: data.response});
    if (history.length > 12) history.splice(0, history.length - 12);
  } catch (error) {
    history.pop();
    addBubble(error.message || 'The assistant is temporarily unavailable. Please try again or contact your IT/security team.', 'assistant');
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = 'Ask';
  }
});

