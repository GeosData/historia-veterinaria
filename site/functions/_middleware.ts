interface Env {
  ANALYTICS?: AnalyticsEngineDataset;
}

const PROJECT_ID = "historia-veterinaria";
const PROBE = /(^|\/)(\.|wp-|wordpress|xmlrpc|phpmyadmin|cgi-bin|@fs|__vite|vendor\/)|\.(php|asp|aspx|jsp|cgi|sql|bak|old|ini|yml|yaml|log|sh)$/i;
const BOT_UA = /bot|crawl|spider|slurp|preview|monitor|curl|wget|python|go-http|httpclient|scanner|headless|lighthouse|zgrab|masscan|nuclei/i;

function fnv1a(str: string): string {
  let hash = 0x811c9dc5;
  for (let i = 0; i < str.length; i++) {
    hash ^= str.charCodeAt(i);
    hash = Math.imul(hash, 0x01000193);
  }
  return (hash >>> 0).toString(16);
}

export const onRequest: PagesFunction<Env> = async ({ request, next, env }) => {
  const response = await next();
  const { pathname } = new URL(request.url);
  const ua = request.headers.get("user-agent") || "";
  const isPage = response.status === 200 && (response.headers.get("content-type") || "").includes("text/html");

  if (env.ANALYTICS && request.method === "GET" && isPage && !PROBE.test(pathname) && !BOT_UA.test(ua)) {
    const ip = request.headers.get("cf-connecting-ip") || "";
    try {
      env.ANALYTICS.writeDataPoint({
        blobs: [PROJECT_ID, "pageview", pathname, fnv1a(`${ip}:${ua}`)],
        indexes: [PROJECT_ID],
      });
    } catch {
      return response;
    }
  }
  return response;
};
