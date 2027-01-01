import { chromium } from "playwright";
import { mkdir } from "node:fs/promises";

const BASE = process.env.BASE_URL || "http://127.0.0.1:4173";
const OUT = "/opt/cursor/artifacts";

async function snap(page, name) {
  await page.waitForTimeout(1400);
  await page.screenshot({ path: `${OUT}/${name}`, fullPage: false });
  console.log("saved", name);
}

async function main() {
  await mkdir(OUT, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  await page.goto(`${BASE}/#/sports/tennis`, { waitUntil: "networkidle" });
  await snap(page, "tennis-world-gs.png");
  await page.goto(`${BASE}/#/sports/tennis/tennis-ven-wimbledon`, { waitUntil: "networkidle" });
  await snap(page, "tennis-wimbledon-en.png");
  await page.click('button[data-lang="zh-TW"]');
  await page.goto(`${BASE}/#/sports/tennis/tennis-ven-wimbledon`, { waitUntil: "networkidle" });
  await snap(page, "tennis-wimbledon-zh.png");
  await browser.close();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});