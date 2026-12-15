// https://github.com/ram133
// Clifford Ray Hackett | crh2509@icloud.com | 671-IKNOWME
// Free-tier Cloudflare Worker health & webhook ping starter

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const target = url.searchParams.get('url');
    if (!target) {
      return new Response(JSON.stringify({
        service: 'ram133-webhook-ping',
        usage: '/?url=https://ram133.github.io/getpay/',
        support: 'https://www.paypal.com/paypalme/crh2509',
        signal_mobilecoin: 'Iknowme.08'
      }), { headers: { 'Content-Type': 'application/json' } });
    }
    const start = Date.now();
    const res = await fetch(target, { method: 'GET' });
    return new Response(JSON.stringify({
      target,
      status: res.status,
      ms: Date.now() - start
    }), { headers: { 'Content-Type': 'application/json' } });
  }
};
