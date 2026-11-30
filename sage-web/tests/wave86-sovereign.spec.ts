import { test, expect } from '@playwright/test';

test.describe('Wave 86 Sovereign Architecture E2E', () => {
  test('Wave 86 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/fujita-odaka/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('278');

    const r2 = await request.get('/api/blum-liu-xu/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('279');

    const r3 = await request.get('/api/donaldson-futaki/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('280');

    const r4 = await request.get('/api/planetary-jetstream-kite/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('86');
  });
});
