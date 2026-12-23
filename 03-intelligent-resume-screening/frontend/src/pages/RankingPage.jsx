import CandidateCard from "../components/CandidateCard.jsx";
import ScoreBreakdown from "../components/ScoreBreakdown.jsx";

export default function RankingPage() {
  return (
    <section>
      <h2>Ranking</h2>
      <p>Compare candidates and the evidence for each score.</p>
      <CandidateCard />
      <ScoreBreakdown />
    </section>
  );
}
