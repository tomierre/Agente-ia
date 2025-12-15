import { useState, useEffect, useRef } from 'react'

/**
 * Hook personalizado para efecto de escritura con pausas naturales
 * @param {string} text - Texto completo a mostrar
 * @param {number} speed - Velocidad en ms por carácter (default: 30)
 * @param {boolean} enabled - Si el efecto está habilitado (default: true)
 * @returns {string} - Texto mostrado progresivamente
 */
export function useTypingEffect(text, speed = 30, enabled = true) {
  const [displayedText, setDisplayedText] = useState('')
  const [isTyping, setIsTyping] = useState(false)
  const indexRef = useRef(0)
  const timeoutRef = useRef(null)

  useEffect(() => {
    if (!enabled || !text) {
      setDisplayedText(text || '')
      setIsTyping(false)
      return
    }

    // Reset cuando cambia el texto
    if (indexRef.current >= text.length) {
      indexRef.current = 0
      setDisplayedText('')
    }

    setIsTyping(true)

    const typeNextChar = () => {
      if (indexRef.current < text.length) {
        const char = text[indexRef.current]
        const nextChar = indexRef.current + 1 < text.length ? text[indexRef.current + 1] : ''
        
        setDisplayedText(text.substring(0, indexRef.current + 1))
        indexRef.current++

        // Calcular pausa basada en el carácter y contexto
        let pause = speed
        
        // Pausas naturales en puntuación
        if (char === '.' || char === '!' || char === '?') {
          pause = speed * 8 // Pausa más larga al final de oración
        } else if (char === ',' || char === ';' || char === ':') {
          pause = speed * 3 // Pausa media en comas
        } else if (char === '\n') {
          pause = speed * 3 // Pausa en saltos de línea (más tiempo para estructura)
        } else if (char === ' ' && nextChar === '-') {
          pause = speed * 4 // Pausa más larga antes de viñetas
        } else if (char === '-' && nextChar === ' ') {
          pause = speed * 4 // Pausa después de viñeta
        } else if (char === '#' && indexRef.current > 0 && text[indexRef.current - 1] === '\n') {
          pause = speed * 2 // Pausa antes de headers
        } else if (char === '*' && nextChar === ' ') {
          pause = speed * 2 // Pausa antes de negritas
        }

        timeoutRef.current = setTimeout(typeNextChar, pause)
      } else {
        setIsTyping(false)
      }
    }

    // Iniciar el efecto
    typeNextChar()

    return () => {
      if (timeoutRef.current) {
        clearTimeout(timeoutRef.current)
      }
    }
  }, [text, speed, enabled])

  return { displayedText, isTyping }
}
