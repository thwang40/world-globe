import { chromium } from "playwright";
import { mkdir } from "node:fs/promises";

const BASE = process.env.BASE_URL || "http://127.0.0.1:4173";
const OUT = "/opt/cursor/artifacts";

const CASES = [
  { path: "#/sports/baseball/mlb-fenway", lang: null, file: "venue-story-baseball-fenway.png" },
  { path: "#/sports/nfl/nfl-std-lambeau-field", lang: null, file: "venue-story-nfl-lambeau.png" },
  { path: "#/sports/nhl/nhl-std-madison-square-garden", lang: "zh-TW", file: "venue-story-nhl-msg-zh.png" },
];

async function main() {
  await mkdir(OUT, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  for (const { path, lang, file } of CASES) {
    await page.goto(`${BASE}/${path}`, { waitUntil: "networkidle" });
    if (lang) await page.click(`button[data-lang="${lang}"]`);
    await page.locator(".sports-venue-story summary").click();
    await page.waitForTimeout(600);
    await page.screenshot({ path: `${OUT}/${file}` });
    console.log("saved", file);
  }
  await browser.close();
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});