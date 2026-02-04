import { NavLink } from 'react-router-dom';

const navItems = [
  { label: 'Dashboard', to: '/' },
  { label: 'Goals', to: '/goals' },
  { label: 'Progress', to: '/progress' },
  { label: 'Projects', to: '/projects' },
  { label: 'Analytics', to: '/analytics' }
];

const Sidebar = () => {
  return (
    <aside className="hidden min-h-screen w-64 flex-col border-r border-slate-800 bg-midnight px-6 py-8 lg:flex">
      <div className="text-xl font-semibold text-white">SkillForge</div>
      <p className="mt-2 text-sm text-slate-400">Your learning command center</p>
      <nav className="mt-8 flex flex-1 flex-col gap-2">
        {navItems.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            className={({ isActive }) =>
              `rounded-lg px-4 py-2 text-sm font-medium transition ${
                isActive ? 'bg-slate-800 text-white' : 'text-slate-400 hover:bg-slate-900'
              }`
            }
          >
            {item.label}
          </NavLink>
        ))}
      </nav>
      <div className="mt-auto rounded-lg bg-slate-900 px-4 py-3 text-xs text-slate-400">
        Craft intentional growth with guided roadmaps and accountability.
      </div>
    </aside>
  );
};

export default Sidebar;
