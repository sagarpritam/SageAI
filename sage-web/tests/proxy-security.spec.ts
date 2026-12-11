import { test, expect } from '@playwright/test';

const MOCK_E2E_JWT =
  'eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJvcGVyYXRvckBzYWdlYWkuY29tIiwiZW1haWwiOiJvcGVyYXRvckBzYWdlYWkuY29tIiwib3JnIjoib3JnLWUyZSJ9.mock_sig';

const AUTH_HEADERS = {
  Cookie: `sageai_jwt=${MOCK_E2E_JWT}`,
};

type ProxyEndpointCase = {
  method: 'GET' | 'POST' | 'PATCH' | 'DELETE';
  path: string;
  data?: Record<string, unknown>;
};

const PROTECTED_ENDPOINTS: ProxyEndpointCase[] = [
  { method: 'GET', path: '/api/autofix' },
  { method: 'POST', path: '/api/autofix', data: { scan_id: 's1' } },
  { method: 'GET', path: '/api/autofix/patches' },
  { method: 'POST', path: '/api/autofix/patches', data: { finding_id: 'f1' } },
  { method: 'GET', path: '/api/autofix/patches/p1' },
  { method: 'POST', path: '/api/autofix/patches/p1/approve' },
  { method: 'POST', path: '/api/autofix/patches/p1/reject', data: { reason: 'test' } },
  { method: 'GET', path: '/api/scans' },
  { method: 'POST', path: '/api/scan', data: { target: 'https://example.com' } },
  { method: 'GET', path: '/api/scan/s1' },
  { method: 'POST', path: '/api/scan/s1/share' },
  { method: 'DELETE', path: '/api/scan/s1/share' },
  { method: 'GET', path: '/api/scan/s1/pdf' },
  { method: 'GET', path: '/api/org' },
  { method: 'PATCH', path: '/api/org', data: { user_id: 'u1', role: 'admin' } },
  { method: 'POST', path: '/api/billing/portal' },
  { method: 'GET', path: '/api/posture/score' },
  { method: 'GET', path: '/api/audit' },
  { method: 'GET', path: '/api/asm' },
  { method: 'GET', path: '/api/compliance' },
  { method: 'GET', path: '/api/reports/s1' },
  { method: 'GET', path: '/api/reports/s1/debrief' },
  { method: 'GET', path: '/api/reports/s1/hackerone' },
  { method: 'GET', path: '/api/reports/s1/sarif' },
  { method: 'GET', path: '/api/telemetry/metrics' },
  { method: 'GET', path: '/api/telemetry/traces' },
  { method: 'GET', path: '/api/telemetry/traces/t1' },
  { method: 'POST', path: '/api/auth/change-password', data: { current_password: 'a', new_password: 'b' } },
  { method: 'GET', path: '/api/api-keys' },
  { method: 'POST', path: '/api/api-keys', data: { name: 'ci-key' } },
  { method: 'DELETE', path: '/api/api-keys?id=k1' },
  { method: 'GET', path: '/api/analytics' },
  { method: 'GET', path: '/api/webhooks' },
  { method: 'POST', path: '/api/webhooks', data: { url: 'https://example.com/hook' } },
  { method: 'DELETE', path: '/api/webhooks?id=w1' },
  { method: 'GET', path: '/api/integrations/github' },
  { method: 'POST', path: '/api/integrations/github', data: { pat: 'ghp_test' } },
  { method: 'DELETE', path: '/api/integrations/github' },
  { method: 'GET', path: '/api/integrations/status' },
  { method: 'POST', path: '/api/integrations/save', data: { provider: 'slack' } },
  { method: 'POST', path: '/api/integrations/verify', data: { provider: 'slack' } },
  { method: 'POST', path: '/api/ai/chat', data: { message: 'hello' } },
  { method: 'POST', path: '/api/dast/scan', data: { target: 'https://example.com' } },
  { method: 'GET', path: '/api/warroom' },
  { method: 'POST', path: '/api/warroom', data: { event: 'ping' } },
  { method: 'GET', path: '/api/assets' },
  { method: 'GET', path: '/api/assets/export?format=csv' },
  { method: 'POST', path: '/api/assets/discover', data: { target: 'https://example.com' } },
  { method: 'DELETE', path: '/api/assets/a1' },
  { method: 'GET', path: '/api/assets/a1/challenge' },
  { method: 'POST', path: '/api/assets/a1/verify', data: { method: 'dns' } },
  { method: 'POST', path: '/api/scan/s1/cancel' },
  { method: 'GET', path: '/api/scan/s1/findings' },
  { method: 'PATCH', path: '/api/scan/s1/findings/f1/status', data: { status: 'false_positive' } },
  { method: 'PATCH', path: '/api/scan/s1/findings/bulk-status', data: { finding_ids: ['f1'], status: 'confirmed' } },
  { method: 'GET', path: '/api/schedules' },
  { method: 'POST', path: '/api/schedules', data: { target: 'https://example.com', frequency: 'weekly' } },
  { method: 'PATCH', path: '/api/schedules', data: { id: 'sched-1', is_active: false } },
  { method: 'DELETE', path: '/api/schedules?id=sched-1' },
  { method: 'POST', path: '/api/gdpr/retention/purge', data: {} },
];

test.describe('API Proxy Authentication, Path-Traversal & SSRF Security Suite', () => {
  test('enforces 401 Unauthorized without sageai_jwt across all protected proxies', async ({
    request,
  }) => {
    for (const endpoint of PROTECTED_ENDPOINTS) {
      const res = await request.fetch(endpoint.path, {
        method: endpoint.method,
        ...(endpoint.data !== undefined ? { data: endpoint.data } : {}),
      });
      expect(
        res.status(),
        `${endpoint.method} ${endpoint.path} should return 401 when unauthenticated`
      ).toBe(401);
    }
  });

  test('rejects invalid and path-traversal resource IDs with 400 Bad Request', async ({
    request,
  }) => {
    const traversalEndpoints: Array<{
      method: 'GET' | 'POST' | 'DELETE';
      path: string;
      data?: Record<string, unknown>;
    }> = [
      { method: 'GET', path: '/api/autofix/patches/bad..id' },
      { method: 'GET', path: '/api/autofix/patches/%252e%252e' },
      { method: 'GET', path: '/api/autofix/patches/foo%2Fbar' },
      { method: 'POST', path: '/api/autofix/patches/bad..id/approve' },
      { method: 'POST', path: '/api/autofix/patches/bad..id/reject', data: { reason: 'x' } },
      { method: 'GET', path: '/api/scan/bad..id' },
      { method: 'GET', path: '/api/scan/%252e%252e' },
      { method: 'GET', path: '/api/scan/foo%2Fbar' },
      { method: 'POST', path: '/api/scan/bad..id/share' },
      { method: 'GET', path: '/api/scan/bad..id/pdf' },
      { method: 'GET', path: '/api/reports/bad..id' },
      { method: 'GET', path: '/api/reports/%252e%252e' },
      { method: 'GET', path: '/api/reports/foo%2Fbar' },
      { method: 'GET', path: '/api/reports/bad..id/debrief' },
      { method: 'GET', path: '/api/reports/s1/debrief?lang=bad..lang' },
      { method: 'GET', path: '/api/reports/bad..id/hackerone' },
      { method: 'GET', path: '/api/reports/bad..id/sarif' },
      { method: 'GET', path: '/api/telemetry/traces/bad..id' },
      { method: 'GET', path: '/api/revops/contract/bad..id' },
      { method: 'GET', path: '/api/revops/contract/foo%2Fbar' },
      { method: 'POST', path: '/api/revops/contract/bad..id/sign', data: {} },
      { method: 'GET', path: '/api/deployment/pilot-kits/bad..id/download' },
      { method: 'GET', path: '/api/deployment/pilot-kits/%252e%252e/download' },
      { method: 'POST', path: '/api/deployment/pilot-kits/bad..id/verify-ping' },
      { method: 'POST', path: '/api/security/tenants/bad..id/rotate-keys' },
      { method: 'POST', path: '/api/security/tenants/%252e%252e/verify-token', data: {} },
      { method: 'GET', path: '/api/soc/escalation/report/bad..id' },
      { method: 'GET', path: '/api/soc/escalation/report/foo%2Fbar' },
      { method: 'DELETE', path: '/api/api-keys?id=bad..id' },
      { method: 'DELETE', path: '/api/webhooks?id=bad..id' },
      { method: 'DELETE', path: '/api/schedules?id=bad..id' },
      { method: 'DELETE', path: '/api/api-keys' },
      { method: 'DELETE', path: '/api/webhooks' },
      { method: 'DELETE', path: '/api/schedules' },
    ];

    for (const endpoint of traversalEndpoints) {
      const res = await request.fetch(endpoint.path, {
        method: endpoint.method,
        headers: AUTH_HEADERS,
        ...(endpoint.data !== undefined ? { data: endpoint.data } : {}),
      });
      expect(
        res.status(),
        `${endpoint.method} ${endpoint.path} should reject traversal/invalid ID with 400`
      ).toBe(400);
    }
  });

  test('enforces posture subpath, compliance framework, and org role allowlists', async ({
    request,
  }) => {
    const invalidPosturePaths = [
      '/api/posture/compliance/foo%2Fbar',
      '/api/posture/compliance/invalid_fw',
      '/api/posture/remediation/bad..id',
      '/api/posture/quick-wins/%252e%252e',
      '/api/posture/admin/secrets',
      '/api/posture/score/extra/segment',
    ];

    for (const path of invalidPosturePaths) {
      const res = await request.get(path, { headers: AUTH_HEADERS });
      expect(res.status(), `GET ${path} should fail posture allowlist with 400`).toBe(400);
    }

    const badCompliance = await request.get('/api/compliance?framework=invalid_fw', {
      headers: AUTH_HEADERS,
    });
    expect(badCompliance.status()).toBe(400);

    const badRole = await request.patch('/api/org', {
      headers: AUTH_HEADERS,
      data: { user_id: 'user-1', role: 'superadmin' },
    });
    expect(badRole.status()).toBe(400);

    const badOrgUser = await request.patch('/api/org', {
      headers: AUTH_HEADERS,
      data: { user_id: 'bad..id', role: 'admin' },
    });
    expect(badOrgUser.status()).toBe(400);

    const badAssetExport = await request.get('/api/assets/export?format=xml', {
      headers: AUTH_HEADERS,
    });
    expect(badAssetExport.status()).toBe(400);

    const badBulkScan = await request.patch('/api/scan/bad..id/findings/bulk-status', {
      headers: AUTH_HEADERS,
      data: { finding_ids: ['f1'], status: 'confirmed' },
    });
    expect(badBulkScan.status()).toBe(400);

    const badBulkStatus = await request.patch('/api/scan/s1/findings/bulk-status', {
      headers: AUTH_HEADERS,
      data: { finding_ids: ['f1'], status: 'invalid_state' },
    });
    expect(badBulkStatus.status()).toBe(400);
  });

  test('blocks SSRF targets and dangerous URI schemes on POST /api/scan', async ({
    request,
  }) => {
    const blockedTargets = [
      'http://127.0.0.1:8000',
      'http://169.254.169.254/latest/meta-data/',
      'http://localhost:8000',
      'http://[::1]:8000',
      'http://[::ffff:127.0.0.1]:8000',
      'http://metadata.google.internal/',
      'http://redis:6379/',
      'file:///etc/passwd',
      'ftp://example.com',
      'javascript:alert(1)',
    ];

    for (const target of blockedTargets) {
      const res = await request.post('/api/scan', {
        headers: AUTH_HEADERS,
        data: { target },
      });
      expect(res.status(), `POST /api/scan should block SSRF target ${target}`).toBe(400);

      const schedRes = await request.post('/api/schedules', {
        headers: AUTH_HEADERS,
        data: { target, frequency: 'weekly' },
      });
      expect(
        schedRes.status(),
        `POST /api/schedules should block SSRF target ${target}`
      ).toBe(400);

      const discoverRes = await request.post('/api/assets/discover', {
        headers: AUTH_HEADERS,
        data: { target },
      });
      expect(
        discoverRes.status(),
        `POST /api/assets/discover should block SSRF target ${target}`
      ).toBe(400);
    }
  });

  test('rejects malformed JSON and invalid mutation inputs with 400 Bad Request', async ({
    request,
  }) => {
    const malformedJsonEndpoints: Array<{ method: 'POST' | 'PATCH'; path: string }> = [
      { method: 'POST', path: '/api/auth/login' },
      { method: 'POST', path: '/api/auth/register' },
      { method: 'POST', path: '/api/auth/sso/saml/acs' },
      { method: 'POST', path: '/api/auth/sso/saml/login' },
      { method: 'POST', path: '/api/auth/change-password' },
      { method: 'POST', path: '/api/api-keys' },
      { method: 'POST', path: '/api/webhooks' },
      { method: 'POST', path: '/api/integrations/github' },
      { method: 'POST', path: '/api/integrations/save' },
      { method: 'POST', path: '/api/integrations/verify' },
      { method: 'POST', path: '/api/ai/chat' },
      { method: 'POST', path: '/api/dast/scan' },
      { method: 'POST', path: '/api/warroom' },
      { method: 'POST', path: '/api/autofix' },
      { method: 'POST', path: '/api/autofix/patches' },
      { method: 'POST', path: '/api/autofix/patches/p1/reject' },
      { method: 'PATCH', path: '/api/org' },
      { method: 'POST', path: '/api/scan' },
      { method: 'POST', path: '/api/schedules' },
      { method: 'PATCH', path: '/api/schedules' },
      { method: 'POST', path: '/api/revops/drip-touch' },
    ];

    for (const endpoint of malformedJsonEndpoints) {
      const res = await request.fetch(endpoint.path, {
        method: endpoint.method,
        headers: {
          ...AUTH_HEADERS,
          'Content-Type': 'application/json',
        },
        data: '{not-valid-json',
      });
      expect(
        res.status(),
        `${endpoint.method} ${endpoint.path} should reject malformed JSON with 400`
      ).toBe(400);
    }

    const badDripTouch = await request.post('/api/revops/drip-touch', {
      data: { lead_id: 'LEAD-APEX-01', touch_number: 99 },
    });
    expect(badDripTouch.status()).toBe(400);
  });

  test('preserves health and offline demo fallbacks across RevOps, SOC 2, CSPM, Board, SOC, and Security routes', async ({
    request,
  }) => {
    const healthRes = await request.get('/api/health');
    expect(healthRes.status()).toBe(200);
    const healthJson = (await healthRes.json()) as { version?: string; api?: string };
    expect(typeof healthJson.version).toBe('string');
    expect(typeof healthJson.api).toBe('string');

    const fallbackRoutes: Array<{
      method: 'GET' | 'POST';
      path: string;
      data?: Record<string, unknown>;
    }> = [
      { method: 'GET', path: '/api/revops/metrics' },
      { method: 'GET', path: '/api/revops/campaigns' },
      { method: 'GET', path: '/api/revops/leads' },
      { method: 'GET', path: '/api/compliance/soc2/evidence' },
      { method: 'GET', path: '/api/compliance/soc2-auditor/summary' },
      { method: 'GET', path: '/api/telemetry/sensor-mesh/nodes' },
      { method: 'POST', path: '/api/cspm/audit', data: { provider: 'aws' } },
      { method: 'POST', path: '/api/cspm/remediation', data: { finding_type: 'S3_PUBLIC' } },
      { method: 'GET', path: '/api/board/dossier' },
      { method: 'GET', path: '/api/deployment/pilot-kits' },
      { method: 'GET', path: '/api/network/ebpf-policies/list' },
      { method: 'POST', path: '/api/ztna/evaluate', data: { device_managed: true } },
      { method: 'POST', path: '/api/threat-hunting/hunt', data: { hypothesis: 'Lateral movement' } },
      { method: 'POST', path: '/api/threat-modeling/analyze', data: { components: [] } },
      { method: 'GET', path: '/api/security/tenants' },
      { method: 'GET', path: '/api/soc/escalation/incidents' },
      { method: 'GET', path: '/api/soc/playbooks/list' },
    ];

    for (const route of fallbackRoutes) {
      const res = await request.fetch(route.path, {
        method: route.method,
        ...(route.data !== undefined ? { data: route.data } : {}),
      });
      expect(
        res.status(),
        `${route.method} ${route.path} should return 200 with offline demo fallback`
      ).toBe(200);
    }
  });
});
