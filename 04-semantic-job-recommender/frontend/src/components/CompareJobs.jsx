export default function CompareJobs({ items, labels }) {
  if (items.length !== 2) return null;
  const names = (ids) => ids.map((id) => labels[id] ?? id).join(", ") || "None";
  const rows = [
    ["Location", (item) => item.job.location],
    ["Similarity", (item) => item.similarity.toFixed(3)],
    ["Skills you listed", (item) => names(item.gap.matching)],
    ["Missing skills", (item) => names(item.gap.missing)],
  ];
  return (
    <table>
      <caption>Comparison</caption>
      <thead>
        <tr>
          <td />
          {items.map((item) => (
            <th key={item.job.id} scope="col">
              {item.job.title}
            </th>
          ))}
        </tr>
      </thead>
      <tbody>
        {rows.map(([name, value]) => (
          <tr key={name}>
            <th scope="row">{name}</th>
            {items.map((item) => (
              <td key={item.job.id}>{value(item)}</td>
            ))}
          </tr>
        ))}
      </tbody>
    </table>
  );
}
