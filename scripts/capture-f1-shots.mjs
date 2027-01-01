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
  await page.goto(`${BASE}/#/sports/f1`, { waitUntil: "networkidle" });
  await snap(page, "f1-world-calendar.png");
  await page.click('button[data-league="Constructors"]');
  await snap(page, "f1-world-constructors.png");
  await page.goto(`${BASE}/#/sports/f1/f1-circ-monaco`, { waitUntil: "networkidle" });
  await snap(page, "f1-card-monaco-en.png");
  await page.click('button[data-lang="zh-TW"]');
  await page.goto(`${BASE}/#/sports/f1/f1-circ-monaco`, { waitUntil: "networkidle" });
  await snap(page, "f1-card-monaco-zh.png");
  await browser.close();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});