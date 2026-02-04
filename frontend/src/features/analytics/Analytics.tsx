import SectionCard from '../../components/SectionCard';
import StatCard from '../../components/StatCard';

const Analytics = () => {
  return (
    <div className="space-y-6">
      <div className="grid gap-4 lg:grid-cols-3">
        <StatCard label="Completion Rate" value="68%" caption="Across all active goals" />
        <StatCard label="Weekly Pace" value="14 tasks" caption="+12% from last week" />
        <StatCard label="Monthly Focus" value="52 tasks" caption="On track for target" />
      </div>
      <SectionCard title="Consistency Metrics" subtitle="Track focus and discipline">
        <div className="grid gap-4 md:grid-cols-2">
          <div className="rounded-xl bg-slate-900 p-4">
            <p className="text-sm text-slate-400">Active days</p>
            <p className="mt-2 text-xl font-semibold text-white">22 / 30</p>
            <p className="mt-1 text-xs text-slate-500">73% consistency</p>
          </div>
          <div className="rounded-xl bg-slate-900 p-4">
            <p className="text-sm text-slate-400">Focus score</p>
            <p className="mt-2 text-xl font-semibold text-white">8.2 / 10</p>
            <p className="mt-1 text-xs text-slate-500">Based on daily completion</p>
          </div>
        </div>
      </SectionCard>
      <SectionCard title="Time Insights" subtitle="Learning time across intervals">
        <div className="space-y-3">
          {[
            { label: 'Daily average', value: '1.8 hrs' },
            { label: 'Weekly average', value: '12.4 hrs' },
            { label: 'Monthly average', value: '48.6 hrs' }
          ].map((row) => (
            <div key={row.label} className="flex items-center justify-between rounded-lg bg-slate-900 px-4 py-3">
              <p className="text-sm text-slate-300">{row.label}</p>
              <p className="text-sm font-semibold text-white">{row.value}</p>
            </div>
          ))}
        </div>
      </SectionCard>
    </div>
  );
};

export default Analytics;
