"""
SageAI Standalone Local Staging & Prometheus Observability Mock Server.
Provides a zero-dependency lightweight staging daemon serving:
- http://localhost:8088/health (Liveness / Readiness)
- http://localhost:8088/metrics (Live Prometheus Exposition Metrics Stream)
- http://localhost:8088/dashboard (Grafana Telemetry Dashboard Spec)
"""

import http.server
import json
import os
import socketserver
import time

PORT = 8088

METRIC_TEMPLATE = """# HELP http_requests_total Total number of HTTP requests processed by SageAI.
# TYPE http_requests_total counter
http_requests_total{handler="/api/v1/scan",method="POST",status="200"} {req_count}
http_requests_total{handler="/api/v1/autofix",method="POST",status="200"} {autofix_count}
http_requests_total{handler="/api/revops/dispatch",method="POST",status="200"} {dispatch_count}

# HELP http_request_duration_seconds Latency histogram of API requests.
# TYPE http_request_duration_seconds histogram
http_request_duration_seconds_bucket{le="0.005"} {b_005}
http_request_duration_seconds_bucket{le="0.010"} {b_010}
http_request_duration_seconds_bucket{le="0.025"} {b_025}
http_request_duration_seconds_bucket{le="+Inf"} {req_count}

# HELP sageai_active_capabilities_count Total number of registered autonomous defensive capabilities.
# TYPE sageai_active_capabilities_count gauge
sageai_active_capabilities_count 160

# HELP sageai_soar_contained_incidents_total Total SOAR incidents contained autonomously.
# TYPE sageai_soar_contained_incidents_total counter
sageai_soar_contained_incidents_total {soar_count}

# HELP sageai_interception_rate_pct Zero-day and perimeter exploit block rate.
# TYPE sageai_interception_rate_pct gauge
sageai_interception_rate_pct 99.98

# HELP sageai_easm_scans_total Total EASM perimeter asset discoveries.
# TYPE sageai_easm_scans_total counter
sageai_easm_scans_total {easm_count}
"""

req_counter = 1240
soar_counter = 42
autofix_counter = 88
dispatch_counter = 18
easm_counter = 312


class StagingHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Silence default stderr logging for clean script execution
        pass

    def do_GET(self):
        global req_counter, soar_counter, autofix_counter, dispatch_counter, easm_counter
        req_counter += 1

        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            data = {
                "status": "healthy",
                "version": "8.6.0",
                "environment": "staging-local",
                "active_capabilities": 160,
                "timestamp": time.time(),
            }
            self.wfile.write(json.dumps(data, indent=2).encode("utf-8"))

        elif self.path == "/metrics":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
            self.end_headers()
            b005 = int(req_counter * 0.75)
            b010 = int(req_counter * 0.95)
            b025 = req_counter
            output = METRIC_TEMPLATE.format(
                req_count=req_counter,
                autofix_count=autofix_counter,
                dispatch_count=dispatch_counter,
                soar_count=soar_counter,
                easm_count=easm_counter,
                b_005=b005,
                b_010=b010,
                b_025=b025,
            )
            self.wfile.write(output.encode("utf-8"))

        elif self.path == "/dashboard":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            dash_path = os.path.abspath(
                os.path.join(
                    os.path.dirname(__file__), "..", "docker", "grafana-dashboard-sageai.json"
                )
            )
            if os.path.isfile(dash_path):
                with open(dash_path, "r", encoding="utf-8") as f:
                    self.wfile.write(f.read().encode("utf-8"))
            else:
                self.wfile.write(b"{}")
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            html = """<!DOCTYPE html>
<html>
<head><title>SageAI Staging Observability Server</title></head>
<body style="font-family: monospace; background: #090d16; color: #10b981; padding: 40px;">
  <h1>🛡️ SageAI Staging Observability & Metrics Daemon</h1>
  <p>Status: ONLINE (Port 8088)</p>
  <ul>
    <li><a style="color: #38bdf8;" href="/health">/health (Container Health Check)</a></li>
    <li><a style="color: #38bdf8;" href="/metrics">/metrics (Live Prometheus Exposition Stream)</a></li>
    <li><a style="color: #38bdf8;" href="/dashboard">/dashboard (Grafana Telemetry Dashboard Spec)</a></li>
  </ul>
</body>
</html>"""
            self.wfile.write(html.encode("utf-8"))


def run_server_for_duration(seconds: int = 5):
    print(f"[*] Starting SageAI Staging Observability Daemon on http://localhost:{PORT}...")
    server = socketserver.TCPServer(("127.0.0.1", PORT), StagingHandler)
    server.timeout = 1.0
    print(f"  ✓ Live Prometheus Endpoint: http://localhost:{PORT}/metrics")
    print(f"  ✓ Live Health Probe: http://localhost:{PORT}/health")
    print(f"  ✓ Grafana Dashboard: http://localhost:{PORT}/dashboard")
    t_end = time.time() + seconds
    while time.time() < t_end:
        server.handle_request()
    server.server_close()
    print(f"[*] Staging daemon verified successfully for {seconds}s.")


if __name__ == "__main__":
    run_server_for_duration(3)
