import { test, expect } from '@playwright/test';

test.describe('Wave 78 Sovereign Architecture E2E', () => {
  test('Wave 78 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/chiral-de-rham/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('254');

    const r2 = await request.get('/api/bd-chiral-operad/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('255');

    const r3 = await request.get('/api/costello-bv-renorm/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('256');

    const r4 = await request.get('/api/planetary-polar-wind/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('78');
  });
});
