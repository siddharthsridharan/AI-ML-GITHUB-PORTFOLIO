import { useEffect, useState } from "react";

import { getJson, postJson, remove } from "./api/client.js";
import FindJobsPage from "./pages/FindJobsPage.jsx";
import SavedJobsPage from "./pages/SavedJobsPage.jsx";

export default function App() {
  const [tab, setTab] = useState("find");
  const [skills, setSkills] = useState([]);
  const [saved, setSaved] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([getJson("/skills"), getJson("/jobs/saved")])
      .then(([skillList, savedList]) => {
        setSkills(skillList.skills);
        setSaved(savedList.jobs);
      })
      .catch((problem) => setError(problem.message));
  }, []);

  const labels = Object.fromEntries(skills.map((skill) => [skill.id, skill.label]));

  async function toggleSaved(job) {
    try {
      if (saved.some((item) => item.id === job.id)) await remove(`/jobs/saved/${job.id}`);
      else await postJson("/jobs/saved", { job_id: job.id });
      setSaved((await getJson("/jobs/saved")).jobs);
      setError("");
    } catch (problem) {
      setError(problem.message);
    }
  }

  const shared = { labels, saved, toggleSaved };
  return (
    <main>
      <h1>Job Recommender for Students</h1>
      <p>Find jobs that match your skills, see why they match and practise what is missing.</p>
      <p className="notice">All jobs and companies are fictional.</p>
      <nav>
        <button
          type="button"
          aria-current={tab === "find" ? "page" : undefined}
          onClick={() => setTab("find")}
        >
          Find jobs
        </button>
        <button
          type="button"
          aria-current={tab === "saved" ? "page" : undefined}
          onClick={() => setTab("saved")}
        >
          Saved jobs ({saved.length})
        </button>
      </nav>
      {error && <p role="alert">{error}</p>}
      {/* Both pages stay loaded, so results are kept when switching tabs. */}
      <div hidden={tab !== "find"}>
        <FindJobsPage skills={skills} {...shared} />
      </div>
      <div hidden={tab !== "saved"}>
        <SavedJobsPage {...shared} />
      </div>
    </main>
  );
}
