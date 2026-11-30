import { test, expect } from '@playwright/test';

test.describe('Wave 79 Sovereign Architecture E2E', () => {
  test('Wave 79 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/kapustin-orlov/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('257');

    const r2 = await request.get('/api/teleman-cohft/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('258');

    const r3 = await request.get('/api/givental-r-matrix/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('259');

    const r4 = await request.get('/api/planetary-iar/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('79');
  });
});
