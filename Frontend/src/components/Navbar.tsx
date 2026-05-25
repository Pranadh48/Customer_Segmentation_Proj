import { Link, useLocation } from 'react-router-dom';
import { Home, FileSpreadsheet, Braces } from 'lucide-react';

export default function Navbar() {
  const location = useLocation();

  return (
    <nav className="glass-panel" style={{ margin: '1rem', padding: '1rem 2rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
      <Link to="/" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: '1.25rem', fontWeight: 700 }}>
        <span className="text-gradient">Predictive Engine</span>
      </Link>
      
      <div style={{ display: 'flex', gap: '1.5rem' }}>
        <Link to="/" style={{ 
            color: location.pathname === '/' ? 'var(--primary)' : 'var(--text-main)',
            display: 'flex', alignItems: 'center', gap: '0.5rem', transition: 'color 0.2s'
        }}>
          <Home size={18} /> Home
        </Link>
        <Link to="/predict-csv" style={{ 
            color: location.pathname === '/predict-csv' ? 'var(--primary)' : 'var(--text-main)',
            display: 'flex', alignItems: 'center', gap: '0.5rem', transition: 'color 0.2s'
        }}>
          <FileSpreadsheet size={18} /> CSV Upload
        </Link>
        <Link to="/predict-json" style={{ 
            color: location.pathname === '/predict-json' ? 'var(--primary)' : 'var(--text-main)',
            display: 'flex', alignItems: 'center', gap: '0.5rem', transition: 'color 0.2s'
        }}>
          <Braces size={18} /> JSON Input
        </Link>
      </div>
    </nav>
  );
}
