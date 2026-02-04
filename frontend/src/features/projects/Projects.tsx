import SectionCard from '../../components/SectionCard';

const projects = [
  {
    title: 'Microservice Architecture Playbook',
    status: 'In Progress',
    milestone: 'System Design Interviews'
  },
  {
    title: 'React Component Library',
    status: 'Planned',
    milestone: 'Advanced React Patterns'
  }
];

const Projects = () => {
  return (
    <SectionCard title="Milestone Projects" subtitle="Attach portfolio work to each learning milestone">
      <div className="space-y-4">
        {projects.map((project) => (
          <div key={project.title} className="rounded-xl border border-slate-800 bg-slate-900/70 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <p className="text-base font-semibold text-white">{project.title}</p>
                <p className="text-sm text-slate-400">{project.milestone}</p>
              </div>
              <span className="rounded-full bg-indigo-500/10 px-3 py-1 text-xs font-semibold text-indigo-200">
                {project.status}
              </span>
            </div>
            <div className="mt-3 text-xs text-slate-400">Add notes, reflections, and deliverables.</div>
          </div>
        ))}
      </div>
    </SectionCard>
  );
};

export default Projects;
