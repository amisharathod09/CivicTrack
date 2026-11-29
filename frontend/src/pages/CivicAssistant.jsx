
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import ThemeToggle from '../components/ThemeToggle'
import './CivicAssistant.css'
import api, { clearAccessToken } from '../services/api'

function CivicAssistant() {
  const navigate = useNavigate()

  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleAskQuestion = async (event) => {
    event.preventDefault()

    if (!question.trim() || loading) return

    const userQuestion = question.trim()

    setMessages(previous => [
      ...previous,
      { role: 'user', text: userQuestion }
    ])

    setQuestion('')
    setError('')
    setLoading(true)

    try {
      const response = await api.post('/rag/ask', {
        question: userQuestion
      })

      setMessages(previous => [
        ...previous,
        { role: 'assistant', text: response.data.answer }
      ])
    } catch (error) {
      if (error.response?.status === 401) {
        clearAccessToken()
        navigate('/login')
        return
      }

      setError(
        error.response?.data?.detail ||
        'Unable to get an answer. Please try again.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="civic-assistant-page">
    <div className="civic-assistant-theme">
  <ThemeToggle />
</div>
     <div className="civic-assistant-header">
  <h1>✨ Civic Information Assistant</h1>

  <p>
    Ask questions about CivicTrack services and complaint management.
  </p>
</div>

      <div className="civic-chat-box">
        {messages.map((message, index) => (
          <div key={index} className={`chat-message ${message.role}`}>
            <strong>
              {message.role === 'user' ? 'You' : 'Civic Assistant'}
            </strong>
            <p>{message.text}</p>
          </div>
        ))}

        {loading && <p>Assistant is thinking...</p>}

        {error && <p className="chat-error">{error}</p>}
      </div>

      <form onSubmit={handleAskQuestion}>
        <input
          type="text"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="Ask your CivicTrack question..."
          maxLength={1000}
          disabled={loading}
        />

        <button type="submit" disabled={loading || !question.trim()}>
          {loading ? 'Sending...' : 'Ask'}
        </button>
      </form>

      <button type="button" onClick={() => navigate('/citizen')}>
        Back to Dashboard
      </button>
    </div>
  )
}

export default CivicAssistant
