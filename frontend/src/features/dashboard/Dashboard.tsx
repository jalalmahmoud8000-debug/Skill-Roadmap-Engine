import SectionCard from '../../components/SectionCard';
import StatCard from '../../components/StatCard';

const milestones = [
  { title: 'Advanced React Patterns', percent: '72%' },
  { title: 'System Design Interviews', percent: '45%' },
  { title: 'Cloud Infrastructure', percent: '30%' }
];

const Dashboard = () => {
  return (
    <div className="space-y-6">
      <div className="grid gap-4 lg:grid-cols-3">
        <StatCard label="Today" value="3 Tasks" caption="2 milestones advanced" />
        <StatCard label="Streak" value="12 days" caption="Longest streak: 18 days" />
        <StatCard label="Consistency" value="78%" caption="Strong weekly momentum" />
      </div>
      <div className="grid gap-6 lg:grid-cols-[2fr_1fr]">
        <SectionCard title="Current Roadmap" subtitle="Active milestones and next steps">
          <div className="space-y-3">
            {milestones.map((milestone) => (
              <div key={milestone.title} className="rounded-xl bg-slate-900 px-4 py-3">
                <div className="flex items-center justify-between">
                  <span className="text-sm font-medium text-white">{milestone.title}</span>
                  <span className="text-xs text-slate-400">{milestone.percent}</span>
                </div>
                <div className="mt-2 h-1.5 w-full rounded-full bg-slate-800">
                  <div className="h-1.5 rounded-full bg-indigo-500" style={{ width: milestone.percent }} />
                </div>
              </div>
            ))}
          </div>
        </SectionCard>
        <SectionCard title="Daily Focus" subtitle="Top tasks for today">
          <ul className="space-y-3 text-sm text-slate-300">
            <li className="flex items-start gap-3">
              <span className="mt-1 h-2 w-2 rounded-full bg-emerald-400" />
              Review API authentication edge cases
            </li>
            <li className="flex items-start gap-3">
              <span className="mt-1 h-2 w-2 rounded-full bg-amber-400" />
              Build milestone project outline
            </li>
            <li className="flex items-start gap-3">
              <span className="mt-1 h-2 w-2 rounded-full bg-sky-400" />
              Reflect on weekly progress
            </li>
          </ul>
        </SectionCard>
      </div>
    </div>
  );
};

export default Dashboard;
