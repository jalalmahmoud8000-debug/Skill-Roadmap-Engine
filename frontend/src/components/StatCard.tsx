interface StatCardProps {
  label: string;
  value: string;
  caption: string;
}

const StatCard = ({ label, value, caption }: StatCardProps) => {
  return (
    <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <p className="text-xs uppercase tracking-[0.2em] text-slate-500">{label}</p>
      <p className="mt-3 text-2xl font-semibold text-white">{value}</p>
      <p className="mt-2 text-sm text-slate-400">{caption}</p>
    </div>
  );
};

export default StatCard;
