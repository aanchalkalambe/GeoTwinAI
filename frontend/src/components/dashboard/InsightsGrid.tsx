export default function InsightsGrid() {
  const cards = [
    "Flood Risk",
    "Heatwave",
    "Air Quality",
    "Drought",
  ];

  return (
    <div className="grid grid-cols-4 gap-4">
      {cards.map((card) => (
        <div
          key={card}
          className="
            rounded-2xl
            border
            border-zinc-800
            bg-zinc-950
            p-6
            h-48
          "
        >
          <h3 className="text-xl font-semibold text-white">
            {card}
          </h3>
        </div>
      ))}
    </div>
  );
}