import { useState } from 'react';
import { Send, Bot, User } from 'lucide-react';
import { useWebSocket } from '../hooks/useWebSocket';

export const ChatInterface = () => {
  const [messages, setMessages] = useState([
    { id: 1, text: "Hello! I am your Blender AI Studio assistant. How can I help you today?", isBot: true }
  ]);
  const [input, setInput] = useState("");
  const { sendMessage } = useWebSocket('chat-interface-01');

  const handleSend = () => {
    if (!input.trim()) return;
    
    // Add user message
    setMessages(prev => [...prev, { id: Date.now(), text: input, isBot: false }]);
    
    // Send to WS
    sendMessage(input);
    
    // Simulate AI thinking
    setTimeout(() => {
      setMessages(prev => [...prev, { 
        id: Date.now() + 1, 
        text: `Received command: "${input}". Execution engine is currently idle.`, 
        isBot: true 
      }]);
    }, 500);
    
    setInput("");
  };

  return (
    <div className="glass-panel" style={{ height: '400px', display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
      <div className="p-4 border-b" style={{ borderColor: 'var(--border-glass)' }}>
        <h3 className="font-medium flex items-center gap-2">
          <Bot size={18} style={{ color: 'var(--primary)' }} />
          AI Studio Assistant
        </h3>
      </div>
      
      <div className="chat-messages p-4 flex flex-col gap-4">
        {messages.map(msg => (
          <div key={msg.id} className={`flex gap-3 ${msg.isBot ? '' : 'flex-row-reverse'}`}>
            <div className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 ${msg.isBot ? 'bg-primary/20' : 'bg-accent/20'}`}
                 style={{ background: msg.isBot ? 'rgba(74, 222, 128, 0.1)' : 'rgba(96, 165, 250, 0.1)' }}>
              {msg.isBot ? <Bot size={16} style={{ color: 'var(--primary)' }} /> : <User size={16} style={{ color: 'var(--accent)' }} />}
            </div>
            <div className="glass-panel p-3" style={{ maxWidth: '80%', background: msg.isBot ? 'var(--bg-panel)' : 'rgba(96, 165, 250, 0.05)' }}>
              <p className="text-sm">{msg.text}</p>
            </div>
          </div>
        ))}
      </div>
      
      <div className="p-4 pt-0 mt-auto">
        <div className="chat-input">
          <input 
            type="text" 
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSend()}
            placeholder="Type a command to Blender AI..." 
          />
          <button onClick={handleSend} className="hover:text-primary transition-colors">
            <Send size={20} />
          </button>
        </div>
      </div>
    </div>
  );
};
