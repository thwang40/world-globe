import { chromium } from "playwright";
import { mkdir } from "node:fs/promises";

const BASE = process.env.BASE_URL || "http://127.0.0.1:4173";
const OUT = "/opt/cursor/artifacts";

async function snap(page, name) {
  await page.waitForTimeout(1000);
  await page.screenshot({ path: `${OUT}/${name}`, fullPage: false });
  console.log("saved", name);
}

async function main() {
  await mkdir(OUT, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  await page.goto(`${BASE}/#/sports/baseball/mlb-fenway`, { waitUntil: "networkidle" });
  await page.locator(".sports-story summary").click();
  await page.waitForTimeout(500);
  await snap(page, "baseball-fenway-story-en.png");
  await page.goto(`${BASE}/#/sports/baseball/cpbl-intercontinental`, { waitUntil: "networkidle" });
  await page.click('button[data-lang="zh-TW"]');
  await page.locator(".sports-story summary").click();
  await page.waitForTimeout(500);
  await snap(page, "baseball-intercontinental-story-zh.png");
  await browser.close();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});