import { Link } from 'react-router-dom';

const NavigationBar = () => {
  const navStyle: React.CSSProperties = {
    display: 'flex',
    justifyContent: 'flex-start',
    alignItems: 'center',
    padding: '1rem',
    backgroundColor: '#f8f9fa',
    borderBottom: '1px solid #dee2e6',
  };

  const linkStyle: React.CSSProperties = {
    margin: '0 15px',
    textDecoration: 'none',
    color: '#007bff',
    fontWeight: 'bold',
  };

  return (
    <nav style={navStyle}>
      <Link to="/strategy-management" style={linkStyle}>Strategy Management</Link>
      <Link to="/dashboard" style={linkStyle}>Dashboard</Link>
      <Link to="/analysis" style={linkStyle}>Analysis</Link>
      <Link to="/strategy-builder" style={linkStyle}>Strategy Builder</Link>
    </nav>
  );
};

export default NavigationBar;
