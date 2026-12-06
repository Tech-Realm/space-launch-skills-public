// Cloudflare Pages Function: serve the markdown twin of a page to clients that ask for it
// (Accept: text/markdown), so AI agents get facts in one fetch. Everyone else gets HTML.
export async function onRequest(context) {
  const { request, next, env } = context;
  const accept = request.headers.get('Accept') || '';
  const url = new URL(request.url);
  if (request.method === 'GET' && accept.includes('text/markdown') && !url.pathname.endsWith('.md')) {
    const twin = url.pathname === '/' ? '/index.md' : url.pathname.replace(/\/$/, '') + '.md';
    const res = await env.ASSETS.fetch(new URL(twin, url.origin));
    if (res.ok) {
      return new Response(res.body, { headers: { 'Content-Type': 'text/markdown; charset=utf-8', 'Vary': 'Accept', 'Link': '<' + url.origin + url.pathname + '>; rel="canonical"' } });
    }
  }
  const res = await next();
  const out = new Response(res.body, res);
  out.headers.append('Vary', 'Accept');
  return out;
}
