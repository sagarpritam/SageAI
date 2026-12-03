import { proxyWithFallback } from "@/lib/backend-proxy";

export async function GET() {
  return proxyWithFallback("/threat-modeling/templates", getFallbackTemplates, {
    timeoutMs: 5000,
  });
}

function getFallbackTemplates() {
  return {
    status: "success",
    templates: {
      cloud_microservices: {
        name: "Cloud Microservices & Multi-Tenant SaaS",
        description: "Distributed cloud architecture with API Gateway, Auth Microservice, Multi-Tenant Database, and Redis Bus.",
        components: [
          { id: "comp-1", name: "Edge API Gateway", type: "API_GATEWAY", exposure: "PUBLIC" },
          { id: "comp-2", name: "Auth & SSO Service", type: "CORE_SERVICE", exposure: "PRIVATE" },
          { id: "comp-3", name: "Multi-Tenant PostgreSQL", type: "DATA_STORE", exposure: "ISOLATED" },
          { id: "comp-4", name: "Redis Event Stream", type: "MESSAGE_BUS", exposure: "PRIVATE" },
          { id: "comp-5", name: "Autonomous Worker Fleet", type: "CORE_SERVICE", exposure: "PRIVATE" },
        ],
      },
      kubernetes_infrastructure: {
        name: "Kubernetes Sovereign Container Mesh",
        description: "Production Kubernetes cluster with Ingress Controller, Pod-to-Pod Wireguard Service Mesh, and Secrets Vault.",
        components: [
          { id: "k8s-1", name: "NGINX Ingress Controller", type: "API_GATEWAY", exposure: "PUBLIC" },
          { id: "k8s-2", name: "SageAI Core Pod Fleet", type: "CORE_SERVICE", exposure: "PRIVATE" },
          { id: "k8s-3", name: "HashiCorp Vault / KMS", type: "DATA_STORE", exposure: "ISOLATED" },
          { id: "k8s-4", name: "eBPF Kernel Monitor", type: "EDGE_SERVICE", exposure: "PRIVATE" },
        ],
      },
    },
  };
}

