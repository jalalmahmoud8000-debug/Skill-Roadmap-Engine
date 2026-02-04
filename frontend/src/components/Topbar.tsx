import { useState } from 'react';

const Topbar = () => {
  const [darkMode, setDarkMode] = useState(true);

  const toggleTheme = () => {
    setDarkMode(!darkMode);
    document.documentElement.classList.toggle('dark');
  };

  return (
    <header className="flex flex-col gap-4 border-b border-slate-800 bg-midnight px-6 py-6 md:flex-row md:items-center md:justify-between">
      <div>
        <p className="text-sm text-slate-400">Welcome back</p>
        <h1 className="text-2xl font-semibold text-white">SkillForge Dashboard</h1>
      </div>
      <div className="flex flex-col gap-3 md:flex-row md:items-center">
        <button
          onClick={toggleTheme}
          className="rounded-full border border-slate-700 px-4 py-2 text-xs font-semibold uppercase tracking-wide text-slate-200"
        >
          {darkMode ? 'Dark Mode' : 'Light Mode'}
        </button>
        <div className="rounded-full bg-slate-800 px-4 py-2 text-sm text-slate-200">Alex Morgan</div>
      </div>
    </header>
  );
};

export default Topbar;
