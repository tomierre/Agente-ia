import React, { useState, useRef, useEffect } from 'react'
import ReactMarkdown from 'react-markdown'
import AssistantMessage from './AssistantMessage'
import './Chat.css'

const API_URL = 'http://localhost:8000/api/chat'

// Preguntas sugeridas predefinidas
const SUGGESTED_QUESTIONS = [
  'Política de Vacaciones',
  'Proceso de Contratación',
  'Valores de la Empresa',
  'Requisitos Generales',
  'Políticas de Evaluación',
  'Beneficios Adicionales'
]

function Chat() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const messagesEndRef = useRef(null)

  const handleSuggestionClick = (suggestion) => {
    setInput(suggestion)
  }

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  // Scroll mientras se escribe (para el efecto de typing)
  useEffect(() => {
    const timer = setInterval(() => {
      const lastMessage = messages[messages.length - 1]
      if (lastMessage && lastMessage.isTyping) {
        scrollToBottom()
      }
    }, 100) // Scroll cada 100ms mientras escribe

    return () => clearInterval(timer)
  }, [messages])

  const handleSend = async (e) => {
    e.preventDefault()
    
    if (!input.trim() || loading) return

    const userMessage = input.trim()
    setInput('')
    setLoading(true)

    // Agregar mensaje del usuario
    const newUserMessage = { role: 'user', content: userMessage }
    setMessages(prev => [...prev, newUserMessage])

    try {
      // Preparar historial de conversación (últimas 4 interacciones para contexto)
      const recentHistory = messages.slice(-4).map(msg => ({
        role: msg.role,
        content: msg.content
      }))
      
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          message: userMessage,
          conversation_history: recentHistory
        }),
      })

      if (!response.ok) {
        throw new Error(`Error: ${response.status}`)
      }

      const data = await response.json()
      const assistantMessage = { 
        role: 'assistant', 
        content: data.response,
        isTyping: true, // Marcar que está escribiendo
        suggestions: data.suggestions || [] // Sugerencias contextuales
      }
      setMessages(prev => [...prev, assistantMessage])
    } catch (error) {
      console.error('Error al enviar mensaje:', error)
      const errorMessage = {
        role: 'assistant',
        content: 'Lo siento, hubo un error al procesar tu mensaje. Por favor, intenta nuevamente.',
        isTyping: false
      }
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="chat-container">
      <div className="chat-messages">
        {messages.length === 0 && (
          <div className="welcome-message">
            <p>👋 Hola, soy tu Asistente de Desarrollo de Proyectos TechCorp.</p>
            <p>Puedo ayudarte con información sobre las políticas de RR.HH. y proyectos de TechCorp.</p>
            <p>¿En qué puedo ayudarte hoy?</p>
          </div>
        )}
        {messages.map((msg, idx) => {
          const isLastMessage = idx === messages.length - 1
          const shouldAnimate = msg.role === 'assistant' && isLastMessage && msg.isTyping

          const handleTypingComplete = () => {
            setMessages(prev => prev.map((m, i) => 
              i === idx ? { ...m, isTyping: false } : m
            ))
          }

          return (
            <div key={idx} className={`message ${msg.role}`}>
              {msg.role === 'assistant' && (
                <div className="assistant-icon">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 3c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3zm0 14.2c-2.5 0-4.71-1.28-6-3.22.03-1.99 4-3.08 6-3.08 1.99 0 5.97 1.09 6 3.08-1.29 1.94-3.5 3.22-6 3.22z" fill="white"/>
                  </svg>
                </div>
              )}
              <div className="message-content">
                {msg.role === 'assistant' ? (
                  <>
                    <AssistantMessage 
                      content={msg.content}
                      isTyping={shouldAnimate}
                      onTypingComplete={handleTypingComplete}
                    />
                    {/* Mostrar sugerencias contextuales después de que termine de escribir */}
                    {msg.suggestions && msg.suggestions.length > 0 && !shouldAnimate && (
                      <div className="contextual-suggestions">
                        {msg.suggestions.map((suggestion, sugIdx) => (
                          <button
                            key={sugIdx}
                            className="contextual-suggestion-chip"
                            onClick={() => handleSuggestionClick(suggestion)}
                            disabled={loading}
                          >
                            {suggestion}
                          </button>
                        ))}
                      </div>
                    )}
                  </>
                ) : (
                  msg.content
                )}
              </div>
            </div>
          )
        })}
        {loading && (
          <div className="message assistant">
            <div className="assistant-icon">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 3c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3zm0 14.2c-2.5 0-4.71-1.28-6-3.22.03-1.99 4-3.08 6-3.08 1.99 0 5.97 1.09 6 3.08-1.29 1.94-3.5 3.22-6 3.22z" fill="white"/>
              </svg>
            </div>
            <div className="message-content">
              <div className="loading-dots">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>
      <div className="suggestions-container">
        {messages.length === 0 && (
          <div className="suggestions">
            {SUGGESTED_QUESTIONS.map((suggestion, idx) => (
              <button
                key={idx}
                className="suggestion-chip"
                onClick={() => handleSuggestionClick(suggestion)}
                disabled={loading}
              >
                {suggestion}
              </button>
            ))}
          </div>
        )}
      </div>
      <form className="chat-input-form" onSubmit={handleSend}>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Escribe tu pregunta..."
          className="chat-input"
          disabled={loading}
        />
        <button
          type="submit"
          className="chat-send-button"
          disabled={loading || !input.trim()}
        >
          {loading ? (
            <span className="loading-spinner">⏳</span>
          ) : (
            <svg className="send-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M9 6 L15 12 L9 18" stroke="white" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" fill="none"/>
            </svg>
          )}
        </button>
      </form>
    </div>
  )
}

export default Chat
