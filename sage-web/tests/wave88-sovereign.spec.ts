import { test, expect } from '@playwright/test';

test.describe('Wave 88 Sovereign Architecture E2E', () => {
  test('Wave 88 API proxy routes return valid fallback or live payloads', async ({ request }) => {
    const r1 = await request.get('/api/szekelyhidi-calabi/metrics');
    expect(r1.status()).toBe(200);
    expect((await r1.json()).capability).toBe('284');

    const r2 = await request.get('/api/paul-tian-cm/metrics');
    expect(r2.status()).toBe(200);
    expect((await r2.json()).capability).toBe('285');

    const r3 = await request.get('/api/li-xu-volume/metrics');
    expect(r3.status()).toBe(200);
    expect((await r3.json()).capability).toBe('286');

    const r4 = await request.get('/api/planetary-thermospheric-tidal/metrics');
    expect(r4.status()).toBe(200);
    expect((await r4.json()).wave).toBe('88');
  });
});
