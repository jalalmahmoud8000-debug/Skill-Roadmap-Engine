import { useEffect } from 'react';
import { Route, Routes } from 'react-router-dom';
import { setAuthToken } from './api/client';
import Login from './features/auth/Login';
import Analytics from './features/analytics/Analytics';
import Dashboard from './features/dashboard/Dashboard';
import Goals from './features/goals/Goals';
import Progress from './features/progress/Progress';
import Projects from './features/projects/Projects';
import { AuthProvider, useAuth } from './context/AuthContext';
import DashboardLayout from './layouts/DashboardLayout';
import ProtectedRoute from './routes/ProtectedRoute';

const AppRoutes = () => {
  const { token } = useAuth();

  useEffect(() => {
    setAuthToken(token);
  }, [token]);

  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <DashboardLayout />
          </ProtectedRoute>
        }
      >
        <Route index element={<Dashboard />} />
        <Route path="goals" element={<Goals />} />
        <Route path="progress" element={<Progress />} />
        <Route path="projects" element={<Projects />} />
        <Route path="analytics" element={<Analytics />} />
      </Route>
      <Route path="*" element={<Login />} />
    </Routes>
  );
};

const App = () => {
  return (
    <AuthProvider>
      <AppRoutes />
    </AuthProvider>
  );
};

export default App;
