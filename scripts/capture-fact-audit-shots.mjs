import { chromium } from "playwright";
import { mkdir } from "node:fs/promises";

const BASE = process.env.BASE_URL || "http://127.0.0.1:4173";
const OUT = "/opt/cursor/artifacts";

async function main() {
  await mkdir(OUT, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  await page.goto(`${BASE}/#/sports/basketball/tpbl-kaohsiung`, { waitUntil: "networkidle" });
  await page.click('button[data-lang="zh-TW"]');
  await page.waitForTimeout(1200);
  await page.screenshot({ path: `${OUT}/basketball-kaohsiung-zh.png` });
  await page.goto(`${BASE}/#/sports/basketball`, { waitUntil: "networkidle" });
  await page.click('button[data-lang="zh-TW"]');
  await page.click('button[data-league="TPBL"]');
  await page.waitForTimeout(1000);
  await page.screenshot({ path: `${OUT}/basketball-tpbl-lioneers-list-zh.png` });
  await browser.close();
  console.log("saved basketball-kaohsiung-zh.png and basketball-tpbl-lioneers-list-zh.png");
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});