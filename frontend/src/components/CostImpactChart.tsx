import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

interface Props {
  manual: number;
  ai: number;
}

export default function CostImpactChart({ manual, ai }: Props) {
  const data = [
    {
      name: "Manual",
      cost: manual,
    },
    {
      name: "AI",
      cost: ai,
    },
  ];

  return (
    <section className="chart-card">
      <h2>Investigation Cost</h2>

      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <XAxis dataKey="name" />

          <YAxis />

          <Tooltip />

          <Bar dataKey="cost" />
        </BarChart>
      </ResponsiveContainer>
    </section>
  );
}
