/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    remotePatterns: [
      {
        protocol: "http",
        hostname: "localhost",
        port: "8000",
        pathname: "/media/**",
      },
      {
        // Matches the backend's Render URL, e.g. zoeteb-backend.onrender.com.
        // Wildcard covers whatever service name gets picked at deploy time.
        protocol: "https",
        hostname: "*.onrender.com",
        pathname: "/media/**",
      },
    ],
  },
};

module.exports = nextConfig;
