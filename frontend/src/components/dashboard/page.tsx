import DashboardLayout from "@/components/layout/DashboardLayout";
import TopNavbar from "@/components/layout/TopNavbar";

import HeroSection from "@/components/dashboard/HeroSection";
import MetricsBar from "@/components/dashboard/MetricsBar";
import GlobeContainer from "@/components/dashboard/GlobeContainer";
import InsightsGrid from "@/components/dashboard/InsightsGrid";

export default function DashboardPage() {
  return (
    <DashboardLayout>
      <TopNavbar />

      <div className="space-y-8 p-8 bg-black min-h-screen">
        <HeroSection />

        <MetricsBar />

        <GlobeContainer />

        <InsightsGrid />
      </div>
    </DashboardLayout>
  );
}