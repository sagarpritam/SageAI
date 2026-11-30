import { test, expect } from '@playwright/test';

test.describe('Wave 80 Sovereign Architecture E2E', () => {
  test('Wave 80 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/dubrovin-frobenius/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('260');

    const r2 = await request.get('/api/okounkov-pandharipande/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('261');

    const r3 = await request.get('/api/maulik-nekovar/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('262');

    const r4 = await request.get('/api/planetary-telluric/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('80');
  });
});
