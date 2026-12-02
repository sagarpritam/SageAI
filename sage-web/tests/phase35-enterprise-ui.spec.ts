import { test, expect } from "@playwright/test";

test.describe("Phase 3-5 Observability, Compliance Evidence & SCIM UI E2E", () => {
  test("Phase 3-5 proxy routes enforce validation and respond cleanly in live or standalone mode", async ({
    request,
  }) => {
    const finopsRes = await request.get("/api/metrics/finops");
    expect([200, 401, 502, 503]).toContain(finopsRes.status());
    if (finopsRes.status() === 200) {
      const finops = await finopsRes.json();
      expect(finops.llm_quota).toBeDefined();
      expect(finops.scan_quota).toBeDefined();
    }

    const otelRes = await request.get("/api/telemetry/otel?limit=10");
    expect([200, 401, 502, 503]).toContain(otelRes.status());
    if (otelRes.status() === 200) {
      const otel = await otelRes.json();
      expect(Array.isArray(otel.resourceSpans)).toBe(true);
    }

    const soc2Res = await request.get("/api/compliance/soc2-type1");
    expect([200, 401, 502, 503]).toContain(soc2Res.status());
    if (soc2Res.status() === 200) {
      const soc2 = await soc2Res.json();
      expect(soc2.framework).toBe("SOC 2 Type I");
      expect(Array.isArray(soc2.controls)).toBe(true);
    }

    const scimRes = await request.get("/api/scim/v2/Users");
    expect([200, 401, 502, 503]).toContain(scimRes.status());
    if (scimRes.status() === 200) {
      const scim = await scimRes.json();
      expect(scim.schemas).toContain("urn:ietf:params:scim:api:messages:2.0:ListResponse");
    }

    const invalidDlq = await request.post("/api/ops/dlq/bad..id/replay");
    expect(invalidDlq.status()).toBe(400);

    const invalidScim = await request.patch("/api/scim/v2/Users/bad..id", {
      data: { active: false },
    });
    expect(invalidScim.status()).toBe(400);

    const invalidOutcome = await request.post("/api/growth/flywheel/patch-outcome", {
      data: { ci_passed: true },
    });
    expect(invalidOutcome.status()).toBe(400);
  });

  test("Dashboard Observability and Compliance panels render FinOps, Flywheel, DLQ, and SOC 2 Type I evidence", async ({
    context,
    page,
  }) => {
    await context.addCookies([
      {
        name: "sageai_jwt",
        value: "mock_e2e_authenticated_jwt_token",
        domain: "localhost",
        path: "/",
        httpOnly: true,
        secure: false,
        sameSite: "Lax",
      },
    ]);
    await page.addInitScript(() => {
      window.localStorage.setItem("sageai_onboarding_done", "true");
    });

    await page.route("/api/telemetry/metrics", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          timestamp: new Date().toISOString(),
          scan_fleet: {
            backlog_depth: 0,
            running_scans: 1,
            completed_scans: 12,
            failed_scans: 0,
            broker_connected: true,
            worker_concurrency_capacity: 4,
            fleet_status: "healthy",
          },
          alert_operations: {
            p50_latency_ms: 42,
            p95_latency_ms: 95,
            p99_latency_ms: 140,
            sla_compliant: true,
            active_channels_count: 2,
            channels_breakdown: { slack: 1, webhook: 1 },
          },
          threat_feed_intel: {
            last_sync_timestamp: new Date().toISOString(),
            hours_since_sync: 1,
            is_stale: false,
            status: "fresh",
          },
          remediation_velocity: {
            pending_approval: 1,
            dispatched_prs: 5,
            rejected_patches: 0,
            approval_ratio: 1.0,
          },
        }),
      });
    });

    await page.route("/api/telemetry/traces*", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ traces: [] }),
      });
    });

    await page.route("/api/metrics/finops", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          organization_id: "org-e2e",
          plan: "enterprise",
          llm_quota: {
            prompt_tokens: 1200,
            completion_tokens: 450,
            request_count: 8,
            total_cost_usd: 0.42,
            monthly_budget_usd: 250,
            remaining_budget_usd: 249.58,
            quota_exceeded: false,
          },
          scan_quota: {
            scans_this_month: 14,
            max_scans_per_month: -1,
            remaining_scans: -1,
          },
        }),
      });
    });

    await page.route("/api/growth/flywheel", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          organization_id: "org-e2e",
          tenant: {
            exploit_telemetry: {
              total_evaluated: 10,
              poc_verified: 9,
              false_positives: 1,
              false_positive_rate: 0.1,
              precision: 0.9,
            },
            patch_telemetry: {
              total_feedback: 5,
              ci_passed: 5,
              merged_without_edits: 4,
              rejected: 0,
              clean_merge_rate: 0.8,
            },
          },
          provider_leaderboard: [
            {
              provider: "anthropic",
              precision: 0.95,
              false_positive_rate: 0.05,
              clean_merge_rate: 0.9,
              routing_score: 0.93,
              samples: 12,
            },
          ],
        }),
      });
    });

    await page.route("/api/ops/dlq*", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ count: 0, jobs: [] }),
      });
    });

    await page.route("/api/telemetry/otel*", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ resourceSpans: [] }),
      });
    });

    await page.route("/api/compliance/soc2-type1", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          framework: "SOC 2 Type I",
          organization_id: "org-e2e",
          generated_at: new Date().toISOString(),
          audit_chain_head: "a".repeat(64),
          overall_readiness: "audit_ready",
          controls: [
            {
              control_id: "CC6.1",
              title: "Logical Access Controls, MFA & Identity Sync",
              status: "effective",
              evidence: { users_total: 4, scim_active_identities: 2 },
            },
            {
              control_id: "CC8.1",
              title: "Change Management & Human-Approved Automated Remediation",
              status: "effective",
              evidence: { isolated_pr_branch_policy: true },
            },
          ],
        }),
      });
    });

    await page.goto("/dashboard");
    await page.locator('button:has-text("Observability")').click();

    await expect(page.locator("text=Tenant FinOps LLM & Scan Quotas")).toBeVisible();
    await expect(page.locator("text=Plan: enterprise")).toBeVisible();
    await expect(page.locator("text=Closed-Loop Telemetry Flywheel & OTLP")).toBeVisible();
    await expect(page.locator("text=Dead-Letter Queue (DLQ) & Job Replay")).toBeVisible();

    await page.locator('button:has-text("Compliance")').click();
    await page.locator('button:has-text("SOC 2 Type I Evidence")').click();
    await expect(
      page.locator("text=SOC 2 Type I Cryptographic Hash-Chain Evidence")
    ).toBeVisible();
    await expect(page.locator("text=audit_ready")).toBeVisible();
    await expect(page.getByText("CC6.1", { exact: true })).toBeVisible();
    await expect(page.getByText("CC8.1", { exact: true })).toBeVisible();
  });

  test("Settings Enterprise tab renders SCIM v2.0 Directory Sync panel", async ({
    context,
    page,
  }) => {
    await context.addCookies([
      {
        name: "sageai_jwt",
        value: "mock_e2e_authenticated_jwt_token",
        domain: "localhost",
        path: "/",
        httpOnly: true,
        secure: false,
        sameSite: "Lax",
      },
    ]);
    await page.addInitScript(() => {
      window.localStorage.setItem("sageai_onboarding_done", "true");
    });

    await page.route("/api/scim/v2/Users*", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          schemas: ["urn:ietf:params:scim:api:messages:2.0:ListResponse"],
          totalResults: 1,
          startIndex: 1,
          itemsPerPage: 1,
          Resources: [
            {
              id: "usr-scim-1",
              externalId: "ext-1",
              userName: "secops@enterprise.io",
              displayName: "SecOps Engineer",
              active: true,
              role: "member",
            },
          ],
        }),
      });
    });

    await page.goto("/settings");
    await page.locator('button:has-text("Enterprise")').first().click();
    await expect(page.locator("text=SCIM v2.0 Enterprise Directory Sync")).toBeVisible();
    await expect(page.locator("text=secops@enterprise.io")).toBeVisible();
  });
});
