const chatForm = document.querySelector('#chat-form');
const questionInput = document.querySelector('#question');
const chatLog = document.querySelector('#chat-log');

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
  questionInput.value = '';
  try {
    const response = await fetch('/api/chat', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({question})
    });
    const data = await response.json();
    addBubble(data.message, 'assistant');
  } catch (error) {
    addBubble('The assistant is temporarily unavailable. Please try again or contact your IT/security team.', 'assistant');
  }
});

