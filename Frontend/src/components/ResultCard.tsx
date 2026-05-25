import { CheckCircle, AlertCircle } from 'lucide-react';

export default function ResultCard({ result }: { result: any }) {
  const getSegmentationColor = (seg: string) => {
    switch (seg) {
      case 'A': return '#3b82f6';
      case 'B': return '#10b981';
      case 'C': return '#f59e0b';
      case 'D': return '#8b5cf6';
      default: return '#6b7280';
    }
  };

  return (
    <div className="glass-card" style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '1rem 1.5rem' }}>
      <div>
        <p style={{ fontSize: '0.875rem', color: 'var(--text-muted)', marginBottom: '0.25rem' }}>Customer ID</p>
        <p style={{ fontWeight: 600 }}>{result.ID !== undefined ? result.ID : 'N/A'}</p>
      </div>
      
      <div style={{ textAlign: 'right' }}>
        <p style={{ fontSize: '0.875rem', color: 'var(--text-muted)', marginBottom: '0.25rem' }}>Segment</p>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <div style={{ 
            width: '12px', height: '12px', borderRadius: '50%', 
            backgroundColor: getSegmentationColor(result.Segmentation) 
          }} />
          <p style={{ fontWeight: 700, fontSize: '1.25rem', color: getSegmentationColor(result.Segmentation) }}>
            {result.Segmentation}
          </p>
        </div>
      </div>
    </div>
  );
}
