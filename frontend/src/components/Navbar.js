import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { isAuthenticated, logout } from '../utils/auth';
import '../styles.css';

/**
 * Navigation bar component.
 * Shows different links based on authentication status.
 */
function Navbar() {
  const navigate = useNavigate();

  const handleLogout = () => {
    logout(() => navigate('/login', { replace: true }));
  };

  return (
    <nav className="navbar">
      <div className="logo">AthleteGuard AI</div>
      <ul className="nav-links">
        {!isAuthenticated() ? (
          <>
            <li><Link to="/login">Login</Link></li>
          </>
        ) : (
          <>
            <li><Link to="/dashboard">Dashboard</Link></li>
            <li>
              <button
                className="logout-btn"
                onClick={handleLogout}
                style={{
                  background: 'none',
                  border: 'none',
                  color: 'inherit',
                  cursor: 'pointer',
                  fontSize: 'inherit'
                }}
              >
                Logout
              </button>
            </li>
          </>
        )}
      </ul>
    </nav>
  );
}

export default Navbar;