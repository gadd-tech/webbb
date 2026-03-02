import React, { useEffect } from 'react';

function App() {
  useEffect(() => {
    // Redirect to hospital Flask app running on port 5500
    window.location.href = 'http://localhost:5500';
  }, []);

  return (
    <div style={{
      display: 'flex',
      justifyContent: 'center',
      alignItems: 'center',
      height: '100vh',
      fontFamily: 'Plus Jakarta Sans, sans-serif',
      background: '#0F172A',
      color: 'white'
    }}>
      <div style={{ textAlign: 'center' }}>
        <h1 style={{ fontSize: '2.5rem', marginBottom: '1rem' }}>Trinity Neuro & Multispeciality Hospital</h1>
        <p style={{ fontSize: '1.2rem', opacity: 0.8 }}>Loading hospital website...</p>
        <p style={{ marginTop: '2rem' }}>
          <a href="http://localhost:5500" style={{ color: '#0D9488', textDecoration: 'none', fontSize: '1.1rem' }}>
            Click here if not redirected automatically
          </a>
        </p>
      </div>
    </div>
  );
}

export default App;
