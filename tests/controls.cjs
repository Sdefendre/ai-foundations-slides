// Run with Node and Playwright Chromium. No audio playback or network is needed.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const { pathToFileURL } = require('node:url');
const path = require('node:path');

async function main() {
  const browser = await chromium.launch(process.env.CHROME_CHANNEL ? { channel: process.env.CHROME_CHANNEL } : {});
  try {
    const page = await browser.newPage();
    await page.addInitScript(() => {
      HTMLMediaElement.prototype.play = async () => {};
    });
    const url = pathToFileURL(path.join(__dirname, '../index.html')).href;
    await page.goto(url);
    await page.locator('#captionBtn').press('Space');
    const keyboard = await page.evaluate(() => [
      location.hash, document.getElementById('captionBtn').classList.contains('active-toggle'),
    ]);
    await page.goto(url + '#slide-1');
    await page.reload();
    await page.evaluate(() => {
      const auto = document.getElementById('autoBtn');
      auto.click();
      document.querySelector('audio').dispatchEvent(new Event('ended'));
      auto.click();
    });
    // Wait past the 900 ms advance, then check the deck stayed put.
    await page.waitForTimeout(1100);
    const stopped = await page.evaluate(() => location.hash);
    await page.evaluate(() => document.activeElement.blur());
    await page.keyboard.press('Control+t');
    await page.keyboard.press('Control+o');
    const modified = await page.evaluate(() => [
      document.getElementById('captionDrawer').classList.contains('open'),
      document.getElementById('overview').classList.contains('open'),
    ]);
    await page.keyboard.press('Space');
    const next = await page.evaluate(() => location.hash);
    assert.deepEqual({ keyboard, stopped, modified, next }, {
      keyboard: ['#slide-1', true], stopped: '#slide-1', modified: [false, false], next: '#slide-2',
    });
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
