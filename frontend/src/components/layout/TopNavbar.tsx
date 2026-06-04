"use client";

import { Bell, Search, User } from "lucide-react";

export default function TopNavbar() {
  return (
    <header className="h-16 border-b border-zinc-800 bg-zinc-950 flex items-center justify-between px-6 text-white">
      <div className="flex items-center gap-3">
        <Search size={18} />

        <input
          placeholder="Search for a location..."
          className="bg-transparent outline-none"
        />
      </div>

      <div className="flex items-center gap-4">
        <Bell size={18} />
        <User size={18} />
      </div>
    </header>
  );
}