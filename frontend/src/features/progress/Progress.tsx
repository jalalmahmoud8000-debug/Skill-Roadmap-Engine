import SectionCard from '../../components/SectionCard';

const streaks = [
  { label: 'Current streak', value: '12 days' },
  { label: 'Longest streak', value: '18 days' },
  { label: 'Tasks completed', value: '124 total' }
];

const Progress = () => {
  return (
    <div className="space-y-6">
      <SectionCard title="Daily Progress" subtitle="Track consistency and daily completions">
        <div className="grid gap-4 md:grid-cols-3">
          {streaks.map((item) => (
            <div key={item.label} className="rounded-xl bg-slate-900 p-4">
              <p className="text-xs uppercase tracking-[0.2em] text-slate-500">{item.label}</p>
              <p className="mt-2 text-xl font-semibold text-white">{item.value}</p>
            </div>
          ))}
        </div>
      </SectionCard>
      <SectionCard title="Consistency Calendar" subtitle="Review your last 30 days">
        <div className="grid grid-cols-10 gap-2">
          {Array.from({ length: 30 }).map((_, index) => (
            <div
              key={index}
              className={`h-6 w-6 rounded ${index % 3 === 0 ? 'bg-emerald-500/60' : 'bg-slate-800'}`}
            />
          ))}
        </div>
      </SectionCard>
    </div>
  );
};

export default Progress;
