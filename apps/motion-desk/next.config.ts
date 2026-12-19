import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  transpilePackages: ["@mydesk/contracts"],
  poweredByHeader: false,
  agentRules: false,
  devIndicators: false,
  experimental: {
    agentUpgrade: false,
  },
};

export default nextConfig;
