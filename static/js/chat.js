// Client-side chat logic with typing effect, mock interview flow, and quick buttons
const form = document.getElementById('chat-form');
const msgInput = document.getElementById('msg');
const messages = document.getElementById('messages');
let mockInProgress = false;

function appendMessage(text, who='bot'){
  const div = document.createElement('div');
  div.className = 'msg ' + (who==='user' ? 'user' : 'bot');
  const bubble = document.createElement('div');
  bubble.className = 'bubble ' + (who==='user' ? 'user' : 'bot');
  bubble.innerText = text;
  div.appendChild(bubble);
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage(text){
  appendMessage(text, 'user');
  msgInput.value = '';
  
  const res = await fetch('/api/chat', {
    method:'POST', 
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify({message:text})
  });
  
  const data = await res.json();
  
  if(data.error){ 
    appendMessage('Error: '+data.error) 
  }
  else if(data.mock_started){
    // Mock interview started
    mockInProgress = true;
    typingEffect(data.reply);
  }
  else if(data.reply){ 
    typingEffect(data.reply) 
  }
}

function typingEffect(text){
  // Show typing animation then reveal text
  appendMessage('...', 'bot');
  setTimeout(()=>{
    const last = messages.querySelector('.msg.bot:last-child .bubble');
    if(last) last.innerText = text;
  }, 600);
}

function sendPrompt(prompt){
  msgInput.value = prompt;
  msgInput.focus();
  // Auto-submit after brief delay
  setTimeout(() => {
    form.dispatchEvent(new Event('submit'));
  }, 200);
}

form.addEventListener('submit', e=>{
  e.preventDefault();
  const t = msgInput.value.trim();
  if(!t) return;
  sendMessage(t);
});

// Load chat history on page load
async function loadHistory(){
  const res = await fetch('/api/history');
  const hist = await res.json();
  messages.innerHTML = '';
  for(const m of hist){
    appendMessage(m.text, m.from);
  }
}

loadHistory();

// Greeting message
window.addEventListener('load', () => {
  if(messages.children.length === 0){
    setTimeout(() => {
      appendMessage("👋 Hi! I'm here to help you ace your interviews. Ask about resume, HR, technical prep, or type 'start mock interview' to begin. What would you like to work on?", 'bot');
    }, 500);
  }
});

