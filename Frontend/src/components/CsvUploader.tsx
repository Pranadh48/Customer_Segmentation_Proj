import { useState } from 'react';
import { UploadCloud, Loader2 } from 'lucide-react';
import ResultCard from './ResultCard';

export default function CsvUploader() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<any[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setResults(null);
      setError(null);
    }
  };

  const handleUpload = async () => {
    if (!file) return;
    
    setLoading(true);
    setError(null);
    setResults(null);
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
      const response = await fetch('http://127.0.0.1:8000/predict/csv', {
        method: 'POST',
        body: formData,
      });
      
      if (!response.ok) {
        const errData = await response.json().catch(() => null);
        throw new Error(errData?.detail || 'Failed to predict from CSV');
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
        <h2 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>Batch Prediction via <span className="text-gradient">CSV</span></h2>
        <p style={{ color: 'var(--text-muted)' }}>Upload your dataset to predict customer segmentation across thousands of rows at once.</p>
      </div>
      
      <div className="glass-card" style={{ textAlign: 'center', padding: '4rem 2rem', borderStyle: 'dashed', borderWidth: '2px', borderColor: 'rgba(255,255,255,0.15)' }}>
        <UploadCloud size={48} style={{ color: 'var(--primary)', marginBottom: '1.5rem' }} />
        <h3 style={{ marginBottom: '0.5rem', fontSize: '1.25rem' }}>Upload your Dataset</h3>
        <p style={{ color: 'var(--text-muted)', marginBottom: '2rem' }}>Only .csv files with the expected schema are supported</p>
        
        <input 
          type="file" 
          accept=".csv" 
          onChange={handleFileChange}
          style={{ display: 'none' }}
          id="file-upload"
        />
        <label htmlFor="file-upload" className="btn-primary" style={{ display: 'inline-flex', padding: '0.75rem 2rem' }}>
          Browse Files
        </label>
        
        {file && (
          <div style={{ marginTop: '1.5rem', display: 'inline-block', padding: '0.5rem 1rem', background: 'rgba(34, 197, 94, 0.1)', color: 'var(--success)', borderRadius: '8px', border: '1px solid rgba(34, 197, 94, 0.2)' }}>
            Selected: <strong>{file.name}</strong>
          </div>
        )}
      </div>

      {file && (
        <div style={{ marginTop: '2rem', textAlign: 'right' }}>
          <button className="btn-primary" onClick={handleUpload} disabled={loading} style={{ padding: '0.75rem 2rem', fontSize: '1rem' }}>
            {loading ? <><Loader2 size={18} className="spin" /> Processing...</> : 'Run Prediction Model'}
          </button>
        </div>
      )}

      {error && (
        <div className="glass-card animate-fade-in" style={{ marginTop: '2rem', borderColor: 'var(--error)', background: 'rgba(239, 68, 68, 0.05)' }}>
          <p style={{ color: 'var(--error)', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <strong>Error:</strong> {error}
          </p>
        </div>
      )}

      {results && (
        <div className="animate-fade-in" style={{ marginTop: '3rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
            <h3 style={{ fontSize: '1.25rem' }}>Analysis Results</h3>
            <span style={{ padding: '0.25rem 0.75rem', background: 'rgba(255,255,255,0.1)', borderRadius: '999px', fontSize: '0.875rem' }}>
              {results.length} records scored
            </span>
          </div>
          
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1rem' }}>
            {results.slice(0, 50).map((r, i) => (
              <ResultCard key={i} result={r} />
            ))}
          </div>
          {results.length > 50 && (
            <p style={{ color: 'var(--text-muted)', marginTop: '2rem', textAlign: 'center', padding: '1rem', borderTop: '1px solid var(--surface-border)' }}>
              Showing first 50 results. The full prediction batch was successful.
            </p>
          )}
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
