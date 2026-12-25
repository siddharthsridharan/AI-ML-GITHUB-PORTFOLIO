import { useState } from "react";

import { postJson } from "../api/client.js";
import CompareJobs from "../components/CompareJobs.jsx";
import JobCard from "../components/JobCard.jsx";
import ProfileForm from "../components/ProfileForm.jsx";

export default function FindJobsPage({ skills, labels, saved, toggleSaved }) {
  const [results, setResults] = useState(null);
  const [compared, setCompared] = useState([]);
  const [error, setError] = useState("");

  async function search(profile) {
    try {
      setResults((await postJson("/jobs/recommend", profile)).recommendations);
      setCompared([]);
      setError("");
    } catch (problem) {
      setResults(null);
      setError(problem.message);
    }
  }

  function toggleCompared(id) {
    setCompared((ids) =>
      ids.includes(id) ? ids.filter((item) => item !== id) : [...ids, id].slice(-2),
    );
  }

  return (
    <>
      <ProfileForm skills={skills} onSearch={search} />
      {error && <p role="alert">{error}</p>}
      {results?.length === 0 && (
        <p>No jobs share a skill or word with your profile. Try adding another skill.</p>
      )}
      {results?.length > 0 && (
        <section>
          <h2>Your matches</h2>
          <p>
            Similarity compares words. It does not predict whether you will get the job. Choose two
            jobs to compare them.
          </p>
          <CompareJobs
            items={results.filter((item) => compared.includes(item.job.id))}
            labels={labels}
          />
          {results.map((item) => (
            <JobCard
              key={item.job.id}
              item={item}
              labels={labels}
              isSaved={saved.some((job) => job.id === item.job.id)}
              onSave={() => toggleSaved(item.job)}
              isCompared={compared.includes(item.job.id)}
              onCompare={() => toggleCompared(item.job.id)}
            />
          ))}
        </section>
      )}
    </>
  );
}
