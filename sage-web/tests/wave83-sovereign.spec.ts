import { test, expect } from '@playwright/test';

test.describe('Wave 83 Sovereign Architecture E2E', () => {
  test('Wave 83 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/kollar-mori/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('269');

    const r2 = await request.get('/api/bchm-mmp/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('270');

    const r3 = await request.get('/api/kawamata-klt/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('271');

    const r4 = await request.get('/api/planetary-litho-piezo/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('83');
  });
});
