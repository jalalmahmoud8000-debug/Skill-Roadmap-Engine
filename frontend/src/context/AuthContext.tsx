import React, { createContext, useContext, useMemo, useState } from 'react';

interface AuthState {
  token: string | null;
  setToken: (token: string | null) => void;
}

const AuthContext = createContext<AuthState | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [token, setToken] = useState<string | null>(localStorage.getItem('skillforge_token'));

  const handleSetToken = (value: string | null) => {
    setToken(value);
    if (value) {
      localStorage.setItem('skillforge_token', value);
    } else {
      localStorage.removeItem('skillforge_token');
    }
  };

  const value = useMemo(() => ({ token, setToken: handleSetToken }), [token]);

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
};
