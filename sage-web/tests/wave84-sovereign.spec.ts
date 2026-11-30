import { test, expect } from '@playwright/test';

test.describe('Wave 84 Sovereign Architecture E2E', () => {
  test('Wave 84 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/mori-bend-break/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('272');

    const r2 = await request.get('/api/campana-rc/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('273');

    const r3 = await request.get('/api/debarre-fano/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('274');

    const r4 = await request.get('/api/planetary-abyssal-salinity/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('84');
  });
});
