import SectionCard from '../../components/SectionCard';

const goals = [
  {
    title: 'Become a Staff Engineer',
    timeframe: '18 months',
    milestones: 6,
    status: 'Active'
  },
  {
    title: 'Launch Portfolio Projects',
    timeframe: '6 months',
    milestones: 4,
    status: 'Active'
  }
];

const Goals = () => {
  return (
    <SectionCard title="Long-term Goals" subtitle="Define and manage strategic learning objectives">
      <div className="space-y-4">
        {goals.map((goal) => (
          <div key={goal.title} className="rounded-xl border border-slate-800 bg-slate-900/60 p-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <p className="text-base font-semibold text-white">{goal.title}</p>
                <p className="text-sm text-slate-400">{goal.timeframe} · {goal.milestones} milestones</p>
              </div>
              <span className="rounded-full bg-emerald-500/10 px-3 py-1 text-xs font-semibold text-emerald-300">
                {goal.status}
              </span>
            </div>
            <div className="mt-4 flex flex-wrap gap-3">
              <button className="rounded-lg bg-indigo-500 px-4 py-2 text-xs font-semibold text-white">
                View Roadmap
              </button>
              <button className="rounded-lg border border-slate-700 px-4 py-2 text-xs font-semibold text-slate-200">
                Edit Goal
              </button>
            </div>
          </div>
        ))}
      </div>
    </SectionCard>
  );
};

export default Goals;
