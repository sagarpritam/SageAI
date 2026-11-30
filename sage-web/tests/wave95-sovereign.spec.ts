import { test, expect } from "@playwright/test";

test("Wave 95 sovereign dashboard & API smoke", async ({ page }) => {
  await page.goto("http://localhost:3000/dashboard");
  await expect(page).toHaveTitle(/SageAI/i);
});
