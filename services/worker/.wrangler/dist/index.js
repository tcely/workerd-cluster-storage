export default {
  async fetch(request) {
    const path = new URL(request.url).pathname;

    if (path === "/health") {
      return Response.json({ status: "stub-ok" });
    }

    if (path === "/internal/cluster-log") {
      return Response.json({ status: "stub", entries: [] });
    }

    return new Response("Worker stub: not implemented", { status: 501 });
  },
};
