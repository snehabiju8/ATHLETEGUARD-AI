/**
 * Authentication utilities.
 * 
 * This module provides helpers for managing tokens, checking auth status,
 * and logging out users.
 */

const TOKEN_KEY = 'authToken';
const EXPIRES_AT_KEY = 'authTokenExpiresAt';

/**
 * Store token with optional expiration timestamp.
 * 
 * @param {string} token - JWT or session token
 * @param {number} expiresInHours - Optional: hours until expiration (default: 24)
 */
export const saveAuthToken = (token, expiresInHours = 24) => {
  const expiresAt = Date.now() + expiresInHours * 60 * 60 * 1000;
  localStorage.setItem(TOKEN_KEY, token);
  localStorage.setItem(EXPIRES_AT_KEY, expiresAt.toString());
};

/**
 * Clear all authentication data.
 * Call this on logout.
 */
export const clearAuthToken = () => {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(EXPIRES_AT_KEY);
};

/**
 * Check if token exists and is not expired.
 * Returns true only if token is valid and fresh.
 * 
 * @returns {boolean} True if authenticated and token is valid
 */
export const isAuthenticated = () => {
  const token = localStorage.getItem(TOKEN_KEY);
  const expiresAt = localStorage.getItem(EXPIRES_AT_KEY);

  // No token → not authenticated
  if (!token) {
    return false;
  }

  // Token exists but no expiration time → assume valid (backward compat)
  if (!expiresAt) {
    return true;
  }

  // Token expired → clear it and return false
  const now = Date.now();
  if (now > parseInt(expiresAt, 10)) {
    clearAuthToken();
    return false;
  }

  // Token is valid and not expired
  return true;
};

/**
 * Get the current auth token (if valid).
 * 
 * @returns {string|null} Token if valid, null otherwise
 */
export const getAuthToken = () => {
  if (isAuthenticated()) {
    return localStorage.getItem(TOKEN_KEY);
  }
  clearAuthToken();
  return null;
};

/**
 * Logout user and clear all auth data.
 * Optionally call backend logout endpoint.
 * 
 * @param {function} onLogoutCallback - Optional callback after logout
 */
export const logout = async (onLogoutCallback) => {
  try {
    // Optionally notify backend
    await fetch('/api/logout', { method: 'POST' });
  } catch (err) {
    // Ignore backend errors; client-side logout still succeeds
  }

  // Clear local auth data
  clearAuthToken();

  // Execute callback (typically navigate to /login)
  if (onLogoutCallback) {
    onLogoutCallback();
  }
};
