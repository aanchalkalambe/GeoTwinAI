export default function HeroSection() {
  return (
    <section className="space-y-6">
      <div className="inline-flex items-center gap-2 rounded-full bg-green-500/10 px-4 py-2 text-green-400">
        ● LIVE
      </div>

      <div>
        <h1 className="text-6xl font-bold text-white leading-tight">
          Environmental Intelligence
          <br />
          for a Sustainable India
        </h1>

        <p className="mt-4 text-zinc-400 text-lg max-w-2xl">
          Real-time monitoring, climate forecasting,
          disaster prediction and AI-powered insights.
        </p>
      </div>
    </section>
  );
}