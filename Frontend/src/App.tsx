import { Routes, Route, Link } from 'react-router-dom';
import { Database, Zap, ShieldCheck } from 'lucide-react';
import Navbar from './components/Navbar';
import CsvUploader from './components/CsvUploader';
import JsonPredictor from './components/JsonPredictor';

function Home() {
  return (
    <div className="animate-fade-in" style={{ textAlign: 'center', maxWidth: '800px', margin: '0 auto', paddingTop: '3rem' }}>
      <h1 style={{ fontSize: '3.5rem', marginBottom: '1.5rem', lineHeight: 1.1 }}>
        Next-Generation <br />
        <span className="text-gradient">Customer Segmentation</span>
      </h1>
      <p style={{ fontSize: '1.25rem', color: 'var(--text-muted)', marginBottom: '3rem', maxWidth: '600px', margin: '0 auto 3rem auto' }}>
        Leverage our advanced predictive models to instantly categorize your audience based on key behavioral metrics.
      </p>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '1.5rem', marginBottom: '4rem' }}>
        <div className="glass-card">
          <Zap size={32} style={{ color: 'var(--primary)', marginBottom: '1rem' }} />
          <h3 style={{ marginBottom: '0.5rem' }}>Lightning Fast</h3>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>Optimized inference pipeline delivers predictions in milliseconds.</p>
        </div>
        <div className="glass-card">
          <Database size={32} style={{ color: 'var(--primary)', marginBottom: '1rem' }} />
          <h3 style={{ marginBottom: '0.5rem' }}>Batch Processing</h3>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>Upload bulk CSVs to process thousands of records simultaneously.</p>
        </div>
        <div className="glass-card">
          <ShieldCheck size={32} style={{ color: 'var(--primary)', marginBottom: '1rem' }} />
          <h3 style={{ marginBottom: '0.5rem' }}>Highly Accurate</h3>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>Trained on robust datasets for optimal generalization.</p>
        </div>
      </div>

      <div style={{ display: 'flex', gap: '1rem', justifyContent: 'center' }}>
        <Link to="/predict-csv" className="btn-primary" style={{ padding: '1rem 2rem', fontSize: '1.125rem' }}>
          Get Started
        </Link>
        <Link to="/predict-json" className="glass-card" style={{ padding: '1rem 2rem', border: '1px solid var(--surface-border)', background: 'rgba(255,255,255,0.02)', color: 'var(--text-main)', display: 'inline-block', borderRadius: '8px', fontWeight: 500, textDecoration: 'none' }}>
          Try JSON API
        </Link>
      </div>
    </div>
  );
}

function App() {
  return (
    <>
      <Navbar />
      <main className="container">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/predict-csv" element={<CsvUploader />} />
          <Route path="/predict-json" element={<JsonPredictor />} />
        </Routes>
      </main>
    </>
  );
}

export default App;
