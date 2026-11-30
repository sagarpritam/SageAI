import { test, expect } from '@playwright/test';

test.describe('Wave 82 Sovereign Architecture E2E', () => {
  test('Wave 82 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/fulton-pandharipande/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('266');

    const r2 = await request.get('/api/harris-morrison/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('267');

    const r3 = await request.get('/api/vakil-murphy/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('268');

    const r4 = await request.get('/api/planetary-inner-core-rot/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('82');
  });
});
