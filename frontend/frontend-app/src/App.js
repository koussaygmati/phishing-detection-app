import React, { useState } from 'react';
import './App.css';

function App() {
  const [text, setText] = useState('');
  const [result, setResult] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResult('');

    try {
      const response = await fetch('http://127.0.0.1:5000/predict_text', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ text })
      });

      const data = await response.json();
      setResult(data.prediction);
    } catch (error) {
      setResult('Erreur lors de la prédiction.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <h1>🛡️ Détection de Phishing</h1>
      <form onSubmit={handleSubmit}>
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Entrez un lien ou un email ici..."
          rows={4}
          required
        />
        <button type="submit" disabled={loading}>
          {loading ? 'Analyse en cours...' : 'Analyser'}
        </button>
      </form>

      {result && (
        <div className={`result ${result === 'Phishing' ? 'danger' : 'safe'}`}>
          {result === 'Phishing' ? '❌ Phishing détecté !' : '✅ Ce lien est légitime.'}
        </div>
      )}
    </div>
  );
}

export default App;
