export default function SavedJobsPage({ labels, saved, toggleSaved }) {
  if (saved.length === 0) return <p>No saved jobs yet.</p>;
  return saved.map((job) => (
    <article key={job.id}>
      <h3>{job.title}</h3>
      <p className="muted">
        {job.company}, {job.location}
      </p>
      <p>{job.description}</p>
      <p>Skills: {job.skills.map((id) => labels[id] ?? id).join(", ")}</p>
      <button type="button" onClick={() => toggleSaved(job)}>
        Remove
      </button>
    </article>
  ));
}
