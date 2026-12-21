// 301 www.meterless.com -> meterless.com, keeping path and query string.
// Also force 404 for /_site/* (stale edge-cached copies of a bad deploy, 21 Dec 2026).
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "www.meterless.com") {
    url.protocol = "https:";
    url.hostname = "meterless.com";
    url.port = "";
    return new Response(null, {
      status: 301,
      headers: { Location: url.toString(), "Cache-Control": "public, max-age=3600" },
    });
  }
  if (url.pathname === "/_site" || url.pathname.startsWith("/_site/")) {
    const res = await context.next("/__mp49_not_found__");
    return new Response(res.body, { status: 404, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
  }
  return context.next();
}
