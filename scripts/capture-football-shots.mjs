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
  await page.goto(`${BASE}/#/sports/football`, { waitUntil: "networkidle" });
  await snap(page, "football-world-all.png");
  await page.click('button[data-league="EPL"]');
  await snap(page, "football-epl-filter.png");
  await page.click('button[data-lang="zh-TW"]');
  await snap(page, "football-epl-list-zh.png");
  await page.click('button[data-league="Serie A"]');
  await snap(page, "football-serie-a-list-zh.png");
  await page.click('button[data-lang="en"]');
  await page.goto(`${BASE}/#/sports/football/std-san-siro`, { waitUntil: "networkidle" });
  await snap(page, "football-san-siro-shared.png");
  await page.goto(`${BASE}/#/sports/football/std-westfalenstadion`, { waitUntil: "networkidle" });
  await snap(page, "football-bundesliga-card-en.png");
  await page.goto(`${BASE}/#/sports/football/std-anfield`, { waitUntil: "networkidle" });
  await snap(page, "football-anfield-card-en.png");
  await page.goto(`${BASE}/#/sports/football/std-emirates-stadium`, { waitUntil: "networkidle" });
  await snap(page, "football-emirates-stadium-en.png");
  await page.goto(`${BASE}/#/sports/football/std-camp-nou`, { waitUntil: "networkidle" });
  await page.click('button[data-lang="zh-TW"]').catch(() => {});
  await snap(page, "football-camp-nou-zh.png");
  await page.goto(`${BASE}/#/sports/football/std-san-siro`, { waitUntil: "networkidle" });
  await page.click('button[data-lang="zh-TW"]').catch(() => {});
  await snap(page, "football-san-siro-zh.png");
  await page.goto(`${BASE}/#/sports/football`, { waitUntil: "networkidle" });
  await page.click('button[data-league="East"]');
  await snap(page, "football-mls-east.png");
  await page.click('button[data-league="West"]');
  await snap(page, "football-mls-west.png");
  await page.click('button[data-lang="zh-TW"]');
  await page.goto(`${BASE}/#/sports/football/std-toyota-stadium-japan`, { waitUntil: "networkidle" });
  await snap(page, "football-j1-card-zh.png");
  await page.goto(`${BASE}/#/sports/football/std-taipei-municipal-stadium`, { waitUntil: "networkidle" });
  await page.click('button[data-lang="zh-TW"]');
  await snap(page, "football-tfpl-card-zh.png");
  await browser.close();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});