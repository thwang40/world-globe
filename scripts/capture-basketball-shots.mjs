import { chromium } from "playwright";
import { mkdir } from "node:fs/promises";

const BASE = process.env.BASE_URL || "http://127.0.0.1:4173";
const OUT = "/opt/cursor/artifacts";

async function snap(page, name) {
  await page.waitForTimeout(1200);
  await page.screenshot({ path: `${OUT}/${name}`, fullPage: false });
  console.log("saved", name);
}

async function main() {
  await mkdir(OUT, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  await page.goto(`${BASE}/#/sports/basketball`, { waitUntil: "networkidle" });
  await snap(page, "basketball-world-all.png");
  await page.click('button[data-league="East"]');
  await snap(page, "basketball-nba-east.png");
  await page.click('button[data-league="B.PREMIER"]');
  await snap(page, "basketball-bpremier.png");
  await page.click('button[data-league="EuroLeague"]');
  await snap(page, "basketball-euroleague.png");
  await page.click('button[data-league=""]');
  await page.click('button[data-sport="basketball"]');
  await page.click('button[data-lang="zh-TW"]');
  await page.click('button[data-league="TPBL"]');
  await page.waitForTimeout(800);
  await snap(page, "basketball-taiwan-zh.png");
  await page.goto(`${BASE}/#/sports/basketball`, { waitUntil: "networkidle" });
  await page.click('button[data-league="PBA"]');
  await page.click('button[data-stadium="pba-araneta"]');
  await snap(page, "basketball-pba-venue.png");
  await page.goto(`${BASE}/#/sports/basketball/nba-td`, { waitUntil: "networkidle" });
  await snap(page, "basketball-arena-en.png");
  await page.goto(`${BASE}/#/sports/basketball/tpbl-kaohsiung`, { waitUntil: "networkidle" });
  await page.click('button[data-lang="zh-TW"]');
  await snap(page, "basketball-arena-zh.png");
  await browser.close();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});