export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname.endsWith('.json')) {
      const githubRawUrl = `https://raw.githubusercontent.com/ram133/digital_factory/main${url.pathname}`;
      let response = await caches.default.match(request);
      if (!response) {
        response = await fetch(githubRawUrl);
        response = new Response(response.body, response);
        response.headers.set('Cache-Control', 'public, max-age=60');
        ctx.waitUntil(caches.default.put(request, response.clone()));
      }
      return response;
    }
    return fetch(`https://ram133.github.io/digital_factory${url.pathname}`);
  },
};
