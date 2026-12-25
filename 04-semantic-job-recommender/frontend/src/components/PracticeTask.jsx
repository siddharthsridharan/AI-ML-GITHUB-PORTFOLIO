import { useState } from "react";

import { postJson } from "../api/client.js";

export default function PracticeTask({ id, label }) {
  const [practice, setPractice] = useState(null);
  const [message, setMessage] = useState("");

  async function load(useAi) {
    setMessage("Loading...");
    try {
      setPractice(await postJson("/ai/learning-plan", { skill: id, use_ai: useAi }));
      setMessage("");
    } catch (problem) {
      setMessage(problem.message);
    }
  }

  return (
    <div className="gap">
      <span>
        Missing: <strong>{label}</strong>
      </span>{" "}
      <button type="button" aria-label={`Practise ${label}`} onClick={() => load(false)}>
        Practise
      </button>{" "}
      {practice && (
        <button type="button" onClick={() => load(true)}>
          Try an AI draft
        </button>
      )}
      <div aria-live="polite">
        {message && <p>{message}</p>}
        {practice && (
          <p>
            {practice.task} <span className="muted">({practice.source})</span>
          </p>
        )}
      </div>
    </div>
  );
}
