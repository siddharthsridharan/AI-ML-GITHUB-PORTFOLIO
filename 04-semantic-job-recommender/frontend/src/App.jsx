import { useEffect, useState } from "react";

import { getJson } from "./api/client.js";
import ProfilePage from "./pages/ProfilePage.jsx";
import RecommendationsPage from "./pages/RecommendationsPage.jsx";

const TABS = [
  { label: "Profile", Page: ProfilePage },
  { label: "Recommendations", Page: RecommendationsPage },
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
      <h1>Semantic Job Recommender</h1>
      <p>Recommend relevant jobs from a user profile and explain why each one matches.</p>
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
