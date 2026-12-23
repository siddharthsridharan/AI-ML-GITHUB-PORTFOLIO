import FeedbackButtons from "../components/FeedbackButtons.jsx";
import JobCard from "../components/JobCard.jsx";
import MatchReasons from "../components/MatchReasons.jsx";

export default function RecommendationsPage() {
  return (
    <section>
      <h2>Recommendations</h2>
      <p>Compare jobs and see why they match.</p>
      <JobCard />
      <MatchReasons />
      <FeedbackButtons />
    </section>
  );
}
