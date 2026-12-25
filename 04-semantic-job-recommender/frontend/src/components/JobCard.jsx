import PracticeTask from "./PracticeTask.jsx";

export default function JobCard({
  item,
  labels,
  isSaved,
  onSave,
  isCompared,
  onCompare,
}) {
  const { job, gap, similarity, reasons } = item;
  return (
    <article>
      <h3>{job.title}</h3>
      <p className="muted">
        {job.company}, {job.location}. Similarity {similarity.toFixed(3)}
      </p>
      <p>{job.description}</p>
      <ul>
        {reasons.map((reason) => (
          <li key={reason}>{reason}</li>
        ))}
      </ul>
      <p>
        <strong>
          {gap.matching.length} of {job.skills.length} skills listed.
        </strong>{" "}
        {gap.missing.length === 0 && "No missing skills."}
      </p>
      {gap.missing.map((id) => (
        <PracticeTask key={id} id={id} label={labels[id] ?? id} />
      ))}
      <div className="actions">
        <button type="button" onClick={onSave}>
          {isSaved ? "Remove from saved" : "Save job"}
        </button>
        <label>
          <input type="checkbox" checked={isCompared} onChange={onCompare} /> Compare
        </label>
      </div>
    </article>
  );
}
