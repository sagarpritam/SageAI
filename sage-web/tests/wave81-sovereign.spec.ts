import { test, expect } from '@playwright/test';

test.describe('Wave 81 Sovereign Architecture E2E', () => {
  test('Wave 81 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/kontsevich-manin/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('263');

    const r2 = await request.get('/api/behrend-fantechi/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('264');

    const r3 = await request.get('/api/graber-pandharipande/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('265');

    const r4 = await request.get('/api/planetary-cmb-coupling/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('81');
  });
});
