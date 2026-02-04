interface SectionCardProps {
  title: string;
  subtitle: string;
  children: React.ReactNode;
}

const SectionCard = ({ title, subtitle, children }: SectionCardProps) => {
  return (
    <section className="rounded-2xl border border-slate-800 bg-midnight p-6">
      <div className="mb-4">
        <h2 className="text-lg font-semibold text-white">{title}</h2>
        <p className="text-sm text-slate-400">{subtitle}</p>
      </div>
      {children}
    </section>
  );
};

export default SectionCard;
