import { test, expect } from '@playwright/test';

test.describe('Wave 85 Sovereign Architecture E2E', () => {
  test('Wave 85 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/iskovskikh-manin/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('275');

    const r2 = await request.get('/api/pukhlikov-rigidity/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('276');

    const r3 = await request.get('/api/cheltsov-alpha/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('277');

    const r4 = await request.get('/api/planetary-supercritical-brine/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('85');
  });
});
