import { useState } from 'react';
import { Loader2, Code2 } from 'lucide-react';
import ResultCard from './ResultCard';

const SAMPLE_JSON = `[
  {
    "ID": 101,
    "Gender": "Male",
    "Ever_Married": "No",
    "Age": 22,
    "Graduated": "No",
    "Profession": "Healthcare",
    "Work_Experience": 1.0,
    "Spending_Score": "Low",
    "Family_Size": 4.0,
    "Var_1": "Cat_4"
  }
]`;

export default function JsonPredictor() {
  const [jsonInput, setJsonInput] = useState(SAMPLE_JSON);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<any[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handlePredict = async () => {
    setLoading(true);
    setError(null);
    setResults(null);
    
    let payload;
    try {
      payload = JSON.parse(jsonInput);
      if (!Array.isArray(payload)) {
        payload = [payload];
      }
    } catch (e) {
      setError("Invalid JSON format. Please ensure it is a valid JSON array or object.");
      setLoading(false);
      return;
    }
    
    try {
      const response = await fetch('http://127.0.0.1:8000/predict/json', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });
      
      if (!response.ok) {
        const errData = await response.json().catch(() => null);
        throw new Error(errData?.detail || 'Failed to predict from JSON');
      }
      
      const data = await response.json();
      setResults(data.predictions);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="animate-fade-in" style={{ maxWidth: '800px', margin: '0 auto' }}>
      <div style={{ marginBottom: '2rem' }}>
        <h2 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>Real-time Prediction via <span className="text-gradient">JSON</span></h2>
        <p style={{ color: 'var(--text-muted)' }}>Input raw JSON data to instantly score customers through the predictive engine.</p>
      </div>

      <div className="glass-card" style={{ padding: '0', overflow: 'hidden' }}>
        <div style={{ padding: '1rem 1.5rem', background: 'rgba(0,0,0,0.2)', borderBottom: '1px solid var(--surface-border)', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <Code2 size={18} style={{ color: 'var(--primary)' }} />
          <span style={{ fontWeight: 500, fontSize: '0.875rem' }}>Data Payload</span>
        </div>
        <textarea
          value={jsonInput}
          onChange={(e) => setJsonInput(e.target.value)}
          className="input-field"
          style={{ 
            minHeight: '300px', 
            border: 'none', 
            borderRadius: '0', 
            background: 'transparent',
            resize: 'vertical',
            fontFamily: 'monospace',
            padding: '1.5rem'
          }}
          spellCheck="false"
        />
      </div>

      <div style={{ marginTop: '2rem', textAlign: 'right' }}>
        <button className="btn-primary" onClick={handlePredict} disabled={loading} style={{ padding: '0.75rem 2rem', fontSize: '1rem' }}>
          {loading ? <><Loader2 size={18} className="spin" /> Processing...</> : 'Score Data'}
        </button>
      </div>

      {error && (
        <div className="glass-card animate-fade-in" style={{ marginTop: '2rem', borderColor: 'var(--error)', background: 'rgba(239, 68, 68, 0.05)' }}>
          <p style={{ color: 'var(--error)', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <strong>Error:</strong> {error}
          </p>
        </div>
      )}

      {results && (
        <div className="animate-fade-in" style={{ marginTop: '3rem' }}>
          <h3 style={{ marginBottom: '1.5rem', fontSize: '1.25rem' }}>Scoring Results</h3>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1rem' }}>
            {results.map((r, i) => (
              <ResultCard key={i} result={r} />
            ))}
          </div>
        </div>
      )}

      <style>{`
        .spin {
          animation: spin 1s linear infinite;
        }
        @keyframes spin {
          100% { transform: rotate(360deg); }
        }
      `}</style>
    </div>
  );
}
