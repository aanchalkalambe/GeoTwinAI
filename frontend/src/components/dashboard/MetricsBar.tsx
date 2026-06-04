export default function MetricsBar() {
  const metrics = [
    { label: "Active Alerts", value: "32" },
    { label: "Monitoring Stations", value: "156" },
    { label: "Data Ingested", value: "7.8 TB" },
    { label: "Model Accuracy", value: "98.7%" },
  ];

  return (
    <div className="grid grid-cols-4 gap-4">
      {metrics.map((metric) => (
        <div
          key={metric.label}
          className="
            rounded-2xl
            border
            border-zinc-800
            bg-zinc-950
            p-5
          "
        >
          <h3 className="text-3xl font-bold text-white">
            {metric.value}
          </h3>

          <p className="mt-2 text-zinc-400">
            {metric.label}
          </p>
        </div>
      ))}
    </div>
  );
}