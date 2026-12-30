"""Run a local Chromium check with Python 3.12 and Playwright."""
import os
from pathlib import Path
from playwright.sync_api import expect, sync_playwright


def check(page):
    errors = []
    page.on('pageerror', lambda exception: errors.append(str(exception)))
    page.set_default_timeout(10000)
    page.route('https://**/*', lambda route: route.abort())
    page.route('http://**/*', lambda route: route.abort())
    page.goto((Path(__file__).resolve().parents[1] / 'index.html').as_uri())
    page.locator('#sample').click()
    letter = page.locator('#text').input_value()
    assert letter.strip()
    page.locator('#preview').click()
    page.locator('#open').click()
    expect(page.locator('#body')).to_have_text(letter)
    expect(page.locator('#ice')).to_be_visible()
    assert not errors, errors


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=os.getenv('CHROMIUM_PATH') or None)
        try:
            check(browser.new_page(viewport={'width': 1280, 'height': 850}))
        finally:
            browser.close()
    print('Passed: Compose and open a sample letter without audio')
