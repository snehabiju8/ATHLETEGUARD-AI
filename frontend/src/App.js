import React from 'react';
import {
  BrowserRouter,
  Routes,
  Route,
  Navigate
} from 'react-router-dom';

import Navbar from './components/Navbar';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import {
  isAuthenticated,
  saveAuthToken,
  clearAuthToken,
  getAuthToken
} from './utils/auth';

// Export for use in other components
export {
  isAuthenticated,
  saveAuthToken,
  clearAuthToken,
  getAuthToken
};

// ============================================================================
// ROUTE GUARDS
// ============================================================================

/**
 * Wrap a route that should only be visible to authenticated users.
 */
const ProtectedRoute = ({ children }) => {
  return isAuthenticated()
    ? children
    : <Navigate to="/login" replace />;
};

/**
 * Redirect logged‑in users away from public pages such as login.
 */
const PublicRoute = ({ children }) => {
  return !isAuthenticated()
    ? children
    : <Navigate to="/dashboard" replace />;
};

/**
 * Root application component.
 * 
 * Routes:
 *   / → /login (redirect)
 *   /login → LoginPage (public, for guests only)
 *   /dashboard → DashboardPage (protected, requires auth)
 *   * → / (catch-all)
 */
function App() {
  return (
    <BrowserRouter>
      <Navbar />

      <main>
        <Routes>
          {/* landing page always goes to login */}
          <Route path="/" element={<Navigate to="/login" replace />} />

          {/* login page only for guests */}
          <Route
            path="/login"
            element={
              <PublicRoute>
                <Login />
              </PublicRoute>
            }
          />

          {/* dashboard is protected */}
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute>
                <Dashboard />
              </ProtectedRoute>
            }
          />

          {/* catch‑all */}
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </BrowserRouter>
  );
}

export default App;