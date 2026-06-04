"use client";

import Link from "next/link";
import {
  LayoutDashboard,
  CloudRain,
  Sun,
  Waves,
  Wind,
  AlertTriangle,
  BarChart3,
  Bot,
} from "lucide-react";

const menuItems = [
  {
    title: "Dashboard",
    href: "/dashboard",
    icon: LayoutDashboard,
  },
  {
    title: "Flood Prediction",
    href: "/flood",
    icon: CloudRain,
  },
  {
    title: "Heatwave",
    href: "/heatwave",
    icon: Sun,
  },
  {
    title: "Water Scarcity",
    href: "/water-scarcity",
    icon: Waves,
  },
  {
    title: "Air Quality",
    href: "/air-quality",
    icon: Wind,
  },
  {
    title: "Alerts",
    href: "/alerts",
    icon: AlertTriangle,
  },
  {
    title: "Analytics",
    href: "/analytics",
    icon: BarChart3,
  },
  {
    title: "AI Assistant",
    href: "/assistant",
    icon: Bot,
  },
];

export default function Sidebar() {
  return (
    <aside className="w-72 h-screen bg-zinc-950 border-r border-zinc-800 text-white">
      <div className="p-6">
        <h1 className="text-2xl font-bold">
          GeoTwinAI
        </h1>
      </div>

      <nav className="flex flex-col gap-2 px-4">
        {menuItems.map((item) => {
          const Icon = item.icon;

          return (
            <Link
              key={item.title}
              href={item.href}
              className="
                flex
                items-center
                gap-3
                rounded-lg
                px-4
                py-3
                text-zinc-300
                hover:bg-zinc-900
                hover:text-white
                transition
              "
            >
              <Icon size={18} />
              <span>{item.title}</span>
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}

