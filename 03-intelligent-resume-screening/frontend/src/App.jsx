import { useEffect, useState } from "react";

import { getJson } from "./api/client.js";
import RankingPage from "./pages/RankingPage.jsx";
import ReviewPage from "./pages/ReviewPage.jsx";
import UploadPage from "./pages/UploadPage.jsx";

const TABS = [
  { label: "Upload", Page: UploadPage },
  { label: "Ranking", Page: RankingPage },
  { label: "Review", Page: ReviewPage },
];

export default function App() {
  const [active, setActive] = useState(0);
  const [status, setStatus] = useState("Checking API...");

  useEffect(() => {
    getJson("/health")
      .then((health) => setStatus(`API is running. Build stage: ${health.stage}`))
      .catch(() => setStatus("The API is not reachable. Start Flask on port 8000."));
  }, []);

  const { Page } = TABS[active];
  return (
    <main>
      <h1>Intelligent Resume Screening</h1>
      <p>Match resumes to a job description with explainable rankings and human review.</p>
      <p role="status">{status}</p>
      <nav>
        {TABS.map(({ label }, index) => (
          <button
            key={label}
            type="button"
            aria-current={index === active ? "page" : undefined}
            onClick={() => setActive(index)}
          >
            {label}
          </button>
        ))}
      </nav>
      <Page />
    </main>
  );
}
