using Workerd = import "/workerd/workerd.capnp";

const config :Workerd.Config = (
  services = [
    (name = "main", worker = .worker),
  ],

  sockets = [
    (
      name = "http",
      address = "*:8787",
      http = (),
      service = "main"
    ),
  ]
);

const worker :Workerd.Worker = (
  modules = [
    (name = "index.js", esModule = embed ".wrangler/dist/index.js"),
  ],
  compatibilityDate = "2025-01-01",
);
