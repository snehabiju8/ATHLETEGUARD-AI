import React from 'react';
import { Link } from 'react-router-dom';
import '../styles.css';

function Navbar() {
  return (
    <nav className="navbar">
      <div className="logo">AthleteGuard AI</div>
      <ul className="nav-links">
        <li><Link to="/">Home</Link></li>
        <li><Link to="/dashboard">Dashboard</Link></li>
      </ul>
    </nav>
  );
}

export default Navbar;