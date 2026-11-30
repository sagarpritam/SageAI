import { test, expect } from "@playwright/test";

test("Wave 94 sovereign dashboard & API smoke", async ({ page }) => {
  await page.goto("http://localhost:3000/dashboard");
  await expect(page).toHaveTitle(/SageAI/i);
});
