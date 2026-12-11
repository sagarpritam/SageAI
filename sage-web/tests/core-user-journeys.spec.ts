import { test, expect, type BrowserContext, type Page } from "@playwright/test";

const MOCK_E2E_JWT =
  "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJvcGVyYXRvckBzYWdlYWkuY29tIiwiZW1haWwiOiJvcGVyYXRvckBzYWdlYWkuY29tIiwib3JnIjoib3JnLWUyZSJ9.mock_sig";

async function setAuthSession(context: BrowserContext, page: Page) {
  await context.addCookies([
    {
      name: "sageai_jwt",
      value: MOCK_E2E_JWT,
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
}

const appAlert = (page: Page) =>
  page.locator('[role="alert"]:not(#__next-route-announcer__)');

test.describe("Phase 3 Core Defensive User Journeys & Error States", () => {
  test("Login redirects unauthenticated protected navigation, handles 401 and MFA, then signs in", async ({
    page,
  }) => {
    await page.goto("/scan");
    await expect(page).toHaveURL(/\/login\?from=%2Fscan/);

    await page.locator('input[placeholder="admin@sageai.internal"]').fill("secops@acme.io");
    await page.locator('input[type="password"]').fill("WrongPassword!");

    await page.route("**/api/auth/login", async (route) => {
      const body = route.request().postDataJSON() as {
        password?: string;
        mfa_code?: string;
      };
      if (body.password === "WrongPassword!") {
        await route.fulfill({
          status: 401,
          contentType: "application/json",
          body: JSON.stringify({ error: "Invalid email or password" }),
        });
        return;
      }
      if (!body.mfa_code) {
        await route.fulfill({
          status: 401,
          contentType: "application/json",
          body: JSON.stringify({ error: "mfa_required" }),
        });
        return;
      }
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        headers: {
          "Set-Cookie": `sageai_jwt=${MOCK_E2E_JWT}; Path=/; HttpOnly; SameSite=Lax`,
        },
        body: JSON.stringify({ success: true }),
      });
    });

    await page.getByRole("button", { name: "Authenticate" }).click();
    await expect(appAlert(page)).toContainText("Invalid email or password");

    await page.locator('input[type="password"]').fill("CorrectPass123!");
    await page.getByRole("button", { name: "Authenticate" }).click();

    await expect(page.locator('input[placeholder="000000"]')).toBeVisible();
    await page.locator('input[placeholder="000000"]').fill("123456");
    await page.getByRole("button", { name: "Verify Identity" }).click();

    await expect(page).toHaveURL(/\/dashboard/);
  });

  test("Asset verification surfaces DNS/HTTP errors and transitions to Verified with Scan prefill", async ({
    context,
    page,
  }) => {
    await setAuthSession(context, page);

    let verified = false;
    const assets: Array<{
      id: string;
      asset_type: string;
      value: string;
      is_verified: boolean;
    }> = [];

    await page.route("**/api/asm", async (route) => {
      await route.fulfill({ status: 200, contentType: "application/json", body: "[]" });
    });

    await page.route("**/api/assets?limit=100", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify(
          assets.map((a) => ({ ...a, is_verified: verified }))
        ),
      });
    });

    await page.route("**/api/assets/discover", async (route) => {
      const payload = route.request().postDataJSON() as { target: string };
      assets.push({
        id: "asset-e2e-1",
        asset_type: "domain",
        value: payload.target,
        is_verified: false,
      });
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ discovered: 1 }),
      });
    });

    await page.route("**/api/assets/asset-e2e-1/challenge", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          asset_id: "asset-e2e-1",
          domain: "app.example.com",
          token: "sageai-tok-123",
          is_verified: false,
          dns_challenge: {
            record_type: "TXT",
            host: "_sageai-challenge.app.example.com",
            expected_value: "sageai-verify=sageai-tok-123",
          },
          http_challenge: {
            url: "https://app.example.com/.well-known/sageai-challenge.txt",
            expected_content: "sageai-verify=sageai-tok-123",
          },
        }),
      });
    });

    await page.route("**/api/assets/asset-e2e-1/verify", async (route) => {
      const body = route.request().postDataJSON() as { method: string };
      if (body.method === "dns") {
        await route.fulfill({
          status: 400,
          contentType: "application/json",
          body: JSON.stringify({
            detail: "DNS TXT record not found for _sageai-challenge.app.example.com",
          }),
        });
        return;
      }
      verified = true;
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ message: "HTTP challenge verified successfully." }),
      });
    });

    await page.goto("/dashboard?tab=asm");
    await page
      .locator('input[placeholder*="Add domain to discover"]')
      .fill("app.example.com");
    await page.getByRole("button", { name: "Add & Discover" }).click();

    await expect(page.getByText("Unverified")).toBeVisible();
    await page.getByRole("button", { name: "Verify Ownership" }).click();
    await expect(page.getByText("_sageai-challenge.app.example.com")).toBeVisible();

    // Error state: DNS TXT verification failure leaves challenge open with error alert
    await page.getByRole("button", { name: "Verify via DNS" }).click();
    await expect(appAlert(page)).toContainText("DNS TXT record not found");

    // Success state: HTTP challenge passes and switches asset to Verified + Scan link
    await page.getByRole("button", { name: "Verify via HTTP" }).click();
    await expect(appAlert(page)).toContainText("HTTP challenge verified");
    await expect(page.getByText("Verified", { exact: true })).toBeVisible();
    await expect(page.locator('a[href="/scan?target=app.example.com"]')).toBeVisible();

    // Inventory filter & formula-safe CSV export controls
    await page.getByLabel("Filter assets").fill("nonexistent.invalid");
    await expect(page.getByText("No assets match current filters.")).toBeVisible();
    await page.getByLabel("Filter assets").fill("app.example");
    await expect(page.getByText("app.example.com")).toBeVisible();
    await expect(page.getByRole("button", { name: "Export CSV" })).toBeEnabled();
  });

  test("Scan page handles unverified probe 403, quota 402, polling progress, and cancellation", async ({
    context,
    page,
  }) => {
    await setAuthSession(context, page);

    let mode: "deny403" | "quota402" | "async" = "deny403";

    await page.route("**/api/scan", async (route) => {
      if (route.request().method() !== "POST") {
        await route.continue();
        return;
      }
      if (mode === "deny403") {
        await route.fulfill({
          status: 403,
          contentType: "application/json",
          body: JSON.stringify({
            detail: "Active vulnerability probing requires verified asset ownership.",
          }),
        });
        return;
      }
      if (mode === "quota402") {
        await route.fulfill({
          status: 402,
          contentType: "application/json",
          body: JSON.stringify({ error: "Monthly scan quota reached." }),
        });
        return;
      }
      await route.fulfill({
        status: 201,
        contentType: "application/json",
        body: JSON.stringify({
          scan_id: "scan-poll-99",
          status: "queued",
        }),
      });
    });

    await page.route("**/api/scan/scan-poll-99", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          id: "scan-poll-99",
          status: "running",
          stage: "network_scanning",
          progress: 50,
        }),
      });
    });

    await page.route("**/api/scan/scan-poll-99/cancel", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ status: "cancelled" }),
      });
    });

    await page.goto("/scan?target=app.example.com");
    const targetInput = page.locator('input[placeholder*="Enter domain"]');
    await expect(targetInput).toHaveValue("app.example.com");

    // 403 active-probe authorization error renders verification guidance link
    await page.locator('input[type="checkbox"]').check();
    await page.getByRole("button", { name: "Start Scan" }).click();
    await expect(appAlert(page)).toContainText("verified asset ownership");
    await expect(page.locator('a[href="/dashboard?tab=asm"]')).toBeVisible();

    // 402 quota limit renders pricing link
    mode = "quota402";
    await page.locator('input[type="checkbox"]').uncheck();
    await page.getByRole("button", { name: "Start Scan" }).click();
    await expect(appAlert(page)).toContainText("Monthly scan quota reached");
    await expect(page.locator('a[href="/pricing"]')).toBeVisible();

    // Running scan polls progress and supports user cancellation
    mode = "async";
    await page.getByRole("button", { name: "Start Scan" }).click();
    await expect(page.getByRole("button", { name: "Cancel Scan" })).toBeVisible();
    await expect(page.getByText(/Phase: NETWORK_SCANNING/i)).toBeVisible({
      timeout: 8000,
    });

    await page.getByRole("button", { name: "Cancel Scan" }).click();
    await expect(page.getByText("Scan cancelled by user.")).toBeVisible();
    await expect(page.getByRole("button", { name: "Start Scan" })).toBeVisible();
  });

  test("Finding triage error recovery, analyst notes, share link, and revocation flow", async ({
    context,
    page,
  }) => {
    await setAuthSession(context, page);

    let failFirstTriage = true;
    let failFirstShare = true;
    const savedPatches: Array<{ status?: string; notes?: string }> = [];

    await page.route("**/api/reports/scan-triage-1", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          id: "scan-triage-1",
          target: "https://app.example.com",
          risk_score: 55,
          risk_level: "Medium",
          findings: [],
          executive_summary: "Advisory summary grounded in HTTP header scan.",
        }),
      });
    });

    await page.route("**/api/scan/scan-triage-1/findings", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify([
          {
            id: "finding-1",
            title: "Missing Security Headers",
            severity: "Medium",
            description: "CSP header missing",
            status: "new",
            source: "http_scanner",
            confidence: 0.95,
            advisory: false,
            evidence: "Missing HTTP headers: Content-Security-Policy",
            remediation_steps: "Add Content-Security-Policy response header.",
          },
          {
            id: "finding-2",
            title: "Certificate Transparency Subdomain",
            severity: "Info",
            description: "Observed in crt.sh",
            status: "new",
            source: "crtsh",
            advisory: true,
          },
        ]),
      });
    });

    await page.route("**/api/scan/scan-triage-1/findings/finding-1/status", async (route) => {
      const payload = route.request().postDataJSON() as { status?: string; notes?: string };
      if (failFirstTriage) {
        failFirstTriage = false;
        await route.fulfill({
          status: 500,
          contentType: "application/json",
          body: JSON.stringify({ error: "Database busy during triage update" }),
        });
        return;
      }
      savedPatches.push(payload);
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ id: "finding-1", ...payload }),
      });
    });

    await page.route("**/api/scan/scan-triage-1/findings/bulk-status", async (route) => {
      const payload = route.request().postDataJSON() as {
        finding_ids: string[];
        status: string;
      };
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          scan_id: "scan-triage-1",
          updated_count: payload.finding_ids.length,
          status: payload.status,
        }),
      });
    });

    await page.route("**/api/scan/scan-triage-1/share", async (route) => {
      if (route.request().method() === "DELETE") {
        await route.fulfill({
          status: 200,
          contentType: "application/json",
          body: JSON.stringify({ status: "revoked" }),
        });
        return;
      }
      if (failFirstShare) {
        failFirstShare = false;
        await route.fulfill({
          status: 500,
          contentType: "application/json",
          body: JSON.stringify({ error: "Share service unavailable" }),
        });
        return;
      }
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          share_token: "e2e-share-tok-77",
          expires_at: "2026-12-18T10:00:00Z",
        }),
      });
    });

    await page.goto("/history/scan-triage-1");
    await expect(page.getByText("Vulnerability Findings (2/2)")).toBeVisible();
    await expect(page.getByText("http_scanner")).toBeVisible();
    await expect(page.getByText("95%")).toBeVisible();
    await expect(page.getByText("Advisory AI").first()).toBeVisible();

    // First triage fails and displays alert without changing Triaged count
    const select = page.getByLabel("Triage status for Missing Security Headers");
    await select.selectOption("false_positive");
    await expect(appAlert(page)).toContainText("Database busy during triage update");
    await expect(page.getByText("0/2")).toBeVisible();

    // Retry triage succeeds -> updates progress counter to 1/2
    await select.selectOption("false_positive");
    await expect(page.getByText("1/2")).toBeVisible();

    // Save analyst triage note
    await page
      .getByLabel("Analyst triage note for Missing Security Headers")
      .fill("Mitigated at CDN edge rules");
    await page.getByRole("button", { name: "Save Note" }).first().click();
    await expect.poll(() => savedPatches.length).toBe(2);
    expect(savedPatches[1].notes).toBe("Mitigated at CDN edge rules");

    // Share link failure surfaces alert, retry generates share URL & revocation clears it
    await page.getByRole("button", { name: "Share Report" }).click();
    await expect(appAlert(page)).toContainText("Share service unavailable");

    await page.getByRole("button", { name: "Share Report" }).click();
    await expect(page.getByText("/report/e2e-share-tok-77").first()).toBeVisible();

    await page.getByRole("button", { name: "Revoke Link" }).click();
    await expect(page.getByText("Public share link revoked.")).toBeVisible();

    // Bulk triage across both findings updates Triaged counter to 2/2
    await page.getByLabel("Select Missing Security Headers").check();
    await page.getByLabel("Select Certificate Transparency Subdomain").check();
    await expect(page.getByText("2 finding(s) selected")).toBeVisible();
    await page.getByLabel("Bulk triage status").selectOption("accepted_risk");
    await page.getByRole("button", { name: "Apply Bulk Triage" }).click();
    await expect(page.getByText("2/2")).toBeVisible();
  });

  test("Public report route handles invalid token and missing/expired report gracefully", async ({
    page,
  }) => {
    await page.goto("/report/bad..token");
    await expect(page.locator("h1")).toContainText("Invalid report link token.");
    await expect(page.getByText("Run your own scan with SageAI")).toBeVisible();

    await page.goto("/report/expired-or-missing-token-123");
    await expect(page.locator("h1")).toContainText(
      /Report not found|Public report unavailable|Could not load report data/i
    );
  });

  test("Scheduled passive scans handle SSRF error, pause/resume, and manual trigger", async ({
    context,
    page,
  }) => {
    await setAuthSession(context, page);

    const schedules: Array<{
      id: string;
      target: string;
      frequency: string;
      is_active: boolean;
      scan_mode: string;
      run_count: number;
      last_run_at: string | null;
      next_run_at: string | null;
    }> = [];

    await page.route("**/api/schedules", async (route) => {
      const method = route.request().method();
      if (method === "GET") {
        await route.fulfill({
          status: 200,
          contentType: "application/json",
          body: JSON.stringify(schedules),
        });
        return;
      }
      if (method === "POST") {
        const body = route.request().postDataJSON() as {
          target: string;
          frequency: string;
        };
        if (body.target.includes("127.0.0.1")) {
          await route.fulfill({
            status: 400,
            contentType: "application/json",
            body: JSON.stringify({
              error: "Scanning private or loopback IP ranges is strictly prohibited.",
            }),
          });
          return;
        }
        schedules.push({
          id: "sched-e2e-1",
          target: `https://${body.target.replace(/^https?:\/\//, "")}`,
          frequency: body.frequency || "daily",
          is_active: true,
          scan_mode: "passive_only",
          run_count: 0,
          last_run_at: null,
          next_run_at: "2026-12-12T10:00:00Z",
        });
        await route.fulfill({
          status: 201,
          contentType: "application/json",
          body: JSON.stringify(schedules[schedules.length - 1]),
        });
        return;
      }
      if (method === "PATCH") {
        const body = route.request().postDataJSON() as {
          id: string;
          action?: string;
          is_active?: boolean;
        };
        const sched = schedules.find((s) => s.id === body.id);
        if (!sched) {
          await route.fulfill({ status: 404, body: "{}" });
          return;
        }
        if (body.action === "trigger") {
          sched.run_count += 1;
          sched.last_run_at = "2026-12-11T10:55:00Z";
          await route.fulfill({
            status: 200,
            contentType: "application/json",
            body: JSON.stringify({
              status: "dispatched",
              scan_id: "scan-sched-101",
              allow_active_probes: false,
              schedule: sched,
            }),
          });
          return;
        }
        if (typeof body.is_active === "boolean") {
          sched.is_active = body.is_active;
        }
        await route.fulfill({
          status: 200,
          contentType: "application/json",
          body: JSON.stringify(sched),
        });
        return;
      }
      await route.continue();
    });

    await page.goto("/dashboard?tab=schedules");
    await expect(page.getByText("Passive Only")).toBeVisible();

    const targetInput = page.locator('input[placeholder="example.com"]');
    await targetInput.fill("127.0.0.1");
    await page.getByRole("button", { name: "Add", exact: true }).click();
    await expect(appAlert(page)).toContainText("private or loopback IP");

    await targetInput.fill("app.example.com");
    await page.getByLabel("Filter schedules").selectOption("daily");
    await page.getByRole("button", { name: "Add", exact: true }).click();

    await expect(page.getByText("https://app.example.com")).toBeVisible();
    await expect(page.getByText("Active", { exact: true })).toBeVisible();

    await page.getByRole("button", { name: "Pause schedule for https://app.example.com" }).click();
    await expect(page.getByText("Paused", { exact: true })).toBeVisible();

    await page.getByRole("button", { name: "Resume schedule for https://app.example.com" }).click();
    await expect(page.getByText("Active", { exact: true })).toBeVisible();

    await page.getByRole("button", { name: "Run scan now for https://app.example.com" }).click();
    await expect(page.getByText("Scan started for https://app.example.com")).toBeVisible();
    await expect(page.locator('a[href="/history/scan-sched-101"]')).toBeVisible();
    await expect(page.getByText(/Runs:\s*1/)).toBeVisible();
  });
});
