import React, { useEffect } from 'react'
import ReactMarkdown from 'react-markdown'
import { useTypingEffect } from './useTypingEffect'

function AssistantMessage({ content, isTyping, onTypingComplete }) {
  const { displayedText, isTyping: stillTyping } = useTypingEffect(
    content || '', 
    30, // velocidad: 30ms por carácter (ajustable: 30-50ms)
    isTyping
  )

  // Notificar cuando termine de escribir
  useEffect(() => {
    if (!stillTyping && isTyping && onTypingComplete) {
      // Pequeño delay para que el cursor desaparezca suavemente
      setTimeout(() => {
        onTypingComplete()
      }, 200)
    }
  }, [stillTyping, isTyping, onTypingComplete])

  // Si no está escribiendo, mostrar contenido completo directamente
  if (!isTyping) {
    return (
      <div className="typing-container">
        <ReactMarkdown>{content}</ReactMarkdown>
      </div>
    )
  }

  return (
    <div className="typing-container">
      <ReactMarkdown>{displayedText}</ReactMarkdown>
      {stillTyping && <span className="typing-cursor">|</span>}
    </div>
  )
}

export default AssistantMessage
