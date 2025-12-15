import React from 'react'
import Chat from './Chat'
import './App.css'

function App() {
  return (
    <div className="app">
      <header className="app-header">
        <h1>Asistente de Desarrollo de Proyectos TechCorp</h1>
        <p className="subtitle">Asistente de RR.HH.</p>
      </header>
      <main className="app-main">
        <Chat />
      </main>
    </div>
  )
}

export default App
