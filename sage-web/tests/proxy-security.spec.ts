import { test, expect } from '@playwright/test';

const MOCK_E2E_JWT =
  'eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJvcGVyYXRvckBzYWdlYWkuY29tIiwiZW1haWwiOiJvcGVyYXRvckBzYWdlYWkuY29tIiwib3JnIjoib3JnLWUyZSJ9.mock_sig';

const AUTH_HEADERS = {
  Cookie: `sageai_jwt=${MOCK_E2E_JWT}`,
};

type ProxyEndpointCase = {
  method: 'GET' | 'POST' | 'PATCH';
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
      method: 'GET' | 'POST';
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
    }
  });

  test('rejects malformed JSON and invalid mutation inputs with 400 Bad Request', async ({
    request,
  }) => {
    const malformedJsonEndpoints: Array<{ method: 'POST' | 'PATCH'; path: string }> = [
      { method: 'POST', path: '/api/autofix' },
      { method: 'POST', path: '/api/autofix/patches' },
      { method: 'POST', path: '/api/autofix/patches/p1/reject' },
      { method: 'PATCH', path: '/api/org' },
      { method: 'POST', path: '/api/scan' },
      { method: 'POST', path: '/api/auth/change-password' },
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

  test('preserves offline demo fallbacks on RevOps, SOC 2, Sensor Mesh, and CSPM routes', async ({
    request,
  }) => {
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
