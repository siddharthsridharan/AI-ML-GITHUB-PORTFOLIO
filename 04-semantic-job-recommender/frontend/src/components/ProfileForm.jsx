import { useState } from "react";

export default function ProfileForm({ skills, onSearch }) {
  const [chosen, setChosen] = useState([]);
  const [interests, setInterests] = useState("");

  function toggle(id) {
    setChosen((ids) => (ids.includes(id) ? ids.filter((item) => item !== id) : [...ids, id]));
  }

  function submit(event) {
    event.preventDefault();
    onSearch({ skills: chosen, interests });
  }

  return (
    <form onSubmit={submit}>
      <fieldset>
        <legend>Skills you can show evidence for</legend>
        {skills.map((skill) => (
          <label key={skill.id} className="chip">
            <input
              type="checkbox"
              checked={chosen.includes(skill.id)}
              onChange={() => toggle(skill.id)}
            />
            {skill.label}
          </label>
        ))}
      </fieldset>
      <label htmlFor="interests">Interests (optional)</label>
      <input
        id="interests"
        maxLength={1000}
        placeholder="For example: dashboards and sales reports"
        value={interests}
        onChange={(event) => setInterests(event.target.value)}
      />
      <p className="muted">Your profile is not stored. Leave out your name and contact details.</p>
      <button type="submit" className="primary" disabled={!chosen.length && !interests.trim()}>
        Find jobs
      </button>
    </form>
  );
}
