import { test, expect } from '@playwright/test';

test.describe('Wave 87 Sovereign Architecture E2E', () => {
  test('Wave 87 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/chen-donaldson-sun/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('281');

    const r2 = await request.get('/api/tian-mabuchi/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('282');

    const r3 = await request.get('/api/bbj-variational/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('283');

    const r4 = await request.get('/api/planetary-noctilucent-ice/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('87');
  });
});
