import React, { useState } from 'react';
import './index.css';

const DOMAIN_DATA = {
  cyber: {
    login_failures: 0.8,
    unusual_location: 0.9,
    payload_anomaly: 0.7
  },
  health: {
    age_risk: 0.6,
    bmi_risk: 0.5,
    bp_anomaly: 0.8
  },
  finance: {
    tx_amount_anomaly: 0.9,
    velocity_risk: 0.85,
    new_device: 1.0
  }
};

function App() {
  const [activeDomain, setActiveDomain] = useState('cyber');
  const [inputs, setInputs] = useState(DOMAIN_DATA['cyber']);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [result, setResult] = useState(null);

  const handleDomainChange = (domain) => {
    setActiveDomain(domain);
    setInputs(DOMAIN_DATA[domain]);
    setResult(null);
  };

  const handleInputChange = (e, key) => {
    setInputs({
      ...inputs,
      [key]: parseFloat(e.target.value) || 0
    });
  };

  const runAnalysis = async () => {
    setIsAnalyzing(true);
    setResult(null);
    try {
      const response = await fetch('http://127.0.0.1:8000/api/v1/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          domain: activeDomain,
          features: inputs
        })
      });
      const data = await response.json();
      
      setTimeout(() => {
        setResult(data);
        setIsAnalyzing(false);
      }, 500); // simulated quantum delay
    } catch (error) {
      console.error(error);
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="app-container">
      <div className="sidebar">
        <div className="brand-title">QuantumLite <span>Core</span></div>
        <button 
          className={`nav-button ${activeDomain === 'cyber' ? 'active' : ''}`}
          onClick={() => handleDomainChange('cyber')}
        >
          [01] Cyber Operations
        </button>
        <button 
          className={`nav-button ${activeDomain === 'health' ? 'active' : ''}`}
          onClick={() => handleDomainChange('health')}
        >
          [02] Bio-Metrics
        </button>
        <button 
          className={`nav-button ${activeDomain === 'finance' ? 'active' : ''}`}
          onClick={() => handleDomainChange('finance')}
        >
          [03] Financial Grid
        </button>

        <div style={{ marginTop: 'auto', padding: '15px', background: 'rgba(0,0,0,0.4)', borderRadius: '4px', border: '1px solid var(--border-color)' }}>
          <h4 style={{ margin: '0 0 10px 0', color: 'var(--accent-cyan)', fontSize: '0.75rem', textTransform: 'uppercase' }}>System Telemetry</h4>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem', fontWeight: 500 }}>
            <span>GPU Cores:</span>
            <span style={{ color: 'var(--accent-cyan)' }}>STANDBY</span>
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem', marginTop: '5px', fontWeight: 500 }}>
            <span>Network:</span>
            <span style={{ color: 'var(--accent-safe)' }}>SECURE</span>
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem', marginTop: '5px', fontWeight: 500 }}>
            <span>Quantum Engine:</span>
            <span style={{ color: 'var(--accent-magenta)' }}>IDLE</span>
          </div>
        </div>
      </div>

      <div className="main-content">
        <h2>Quantum-Inspired Intelligent Assessment</h2>
        
        <div className="dashboard-grid">
          {/* Input Panel */}
          <div className="card">
            <h3 className="card-title">
              Initialization Parameters
            </h3>
            <div className="input-container">
              {Object.keys(inputs).map((key) => (
                <div className="data-input-group" key={key}>
                  <label>{key.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}</label>
                  <input 
                    type="number" 
                    step="0.01" 
                    min="0" 
                    max="1" 
                    value={inputs[key]} 
                    onChange={(e) => handleInputChange(e, key)}
                  />
                </div>
              ))}
            </div>
            <button 
              className="action-btn" 
              style={{ marginTop: '30px' }}
              onClick={runAnalysis}
              disabled={isAnalyzing}
            >
              {isAnalyzing ? 'INITIATING...' : 'EXECUTE SIMULATION'}
            </button>
          </div>

          {/* Results Panel */}
          <div className="card">
             <h3 className="card-title">
              Computation Output
            </h3>
            
            {isAnalyzing && (
              <div style={{ height: '300px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                <div className="spinner"></div>
              </div>
            )}

            {!isAnalyzing && !result && (
              <div style={{ height: '300px', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', opacity: 0.8 }}>
                 <div className="status-badge idle">AWAITING_TELEMETRY</div>
                 <p style={{marginTop:'10px', fontSize:'0.9rem', color: 'var(--text-secondary)'}}>System ready for parallel permutation.</p>
              </div>
            )}

            {!isAnalyzing && result && (
              <div>
                <div style={{ textAlign: 'center' }}>
                  <div className={`status-badge ${
                    result.recommendation.includes('CRITICAL') ? 'critical' : 
                    result.recommendation.includes('MONITOR') || result.recommendation.includes('VERIFY') ? 'monitor' : 'safe'
                  }`}>
                    [ {result.recommendation} ]
                  </div>
                </div>

                <div className={`score-display ${
                    result.decision_score > 0.75 ? 'score-high' : 
                    result.decision_score > 0.4 ? 'score-medium' : 'score-low'
                  }`}>
                  {(result.decision_score * 100).toFixed(1)}<span style={{fontSize: '2rem'}}>%</span>
                  <div style={{ fontSize: '0.85rem', color: 'var(--accent-cyan)', fontWeight: 500, marginTop: '5px', fontFamily: 'var(--font-heading)', letterSpacing: '1px' }}>
                    PROBABILITY RATING: {(result.confidence * 100).toFixed(1)}%
                  </div>
                </div>

                <div className="factors-list" style={{ marginTop: '25px' }}>
                  <div className="factor-item">
                    <div className="factor-header">
                      <span className="factor-name">Fuzzy Inference Map</span>
                      <span className="factor-value" style={{color: 'var(--accent-cyan)'}}>{(result.factors.fuzzy * 100).toFixed(0)}%</span>
                    </div>
                    <div className="progress-container">
                      <div className="progress-bar" style={{ width: `${result.factors.fuzzy * 100}%`, background: 'var(--accent-cyan)' }}></div>
                    </div>
                  </div>

                  <div className="factor-item">
                    <div className="factor-header">
                      <span className="factor-name">Deep Learning Layer</span>
                      <span className="factor-value" style={{color: 'var(--accent-purple)'}}>{(result.factors.ml * 100).toFixed(0)}%</span>
                    </div>
                    <div className="progress-container">
                      <div className="progress-bar" style={{ width: `${result.factors.ml * 100}%`, background: 'var(--accent-purple)' }}></div>
                    </div>
                  </div>

                  <div className="factor-item">
                    <div className="factor-header">
                      <span className="factor-name">Quantum Permutation Engine</span>
                      <span className="factor-value" style={{color: 'var(--accent-magenta)'}}>{(result.factors.prob * 100).toFixed(0)}%</span>
                    </div>
                    <div className="progress-container">
                      <div className="progress-bar" style={{ width: `${result.factors.prob * 100}%`, background: 'var(--accent-magenta)' }}></div>
                    </div>
                  </div>
                </div>

                {result.xai_explanation && (
                    <div className="xai-log">
                        {result.xai_explanation.decision_reason} {result.xai_explanation.confidence_explanation}
                    </div>
                )}
                
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
