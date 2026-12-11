/** @type {import('next').NextConfig} */
const nextConfig = { poweredByHeader: false, images: { remotePatterns: [{ protocol: "https", hostname: "**" }] } };
module.exports = nextConfig;