
const { test, expect } = require('@playwright/test');

// Change this to your website URL
const WEBSITE_URL = 'https://example.com';

test.describe('Website Testing Suite', () => {

    test.beforeEach(async ({ page }) => {
        await page.goto(WEBSITE_URL);
    });

    // Test 1: Check website loads
    test('Website should load successfully', async ({ page }) => {
        await expect(page).toHaveURL(WEBSITE_URL);
        await expect(page.locator('body')).toBeVisible();
    });

    // Test 2: Check page title
    test('Website should have a page title', async ({ page }) => {
        const title = await page.title();

        console.log('Website Title:', title);

        expect(title.length).toBeGreaterThan(0);
    });

    // Test 3: Check page heading
    test('Website should display a heading', async ({ page }) => {
        const heading = page.locator('h1').first();

        await expect(heading).toBeVisible();
    });

    // Test 4: Check navigation links
    test('Navigation links should be visible', async ({ page }) => {
        const links = page.locator('nav a');

        const count = await links.count();

        console.log('Navigation links found:', count);

        expect(count).toBeGreaterThan(0);
    });

    // Test 5: Check images
    test('Images should load correctly', async ({ page }) => {
        const images = page.locator('img');

        const count = await images.count();

        for (let i = 0; i < count; i++) {
            const image = images.nth(i);

            await expect(image).toBeVisible();

            const loaded = await image.evaluate(img =>
                img.complete && img.naturalWidth > 0
            );

            expect(loaded).toBeTruthy();
        }
    });

    // Test 6: Check for JavaScript errors
    test('Website should not have JavaScript errors', async ({ page }) => {
        const errors = [];

        page.on('pageerror', error => {
            errors.push(error.message);
        });

        await page.reload();

        await page.waitForLoadState('networkidle');

        expect(errors).toEqual([]);
    });

    // Test 7: Check broken links
    test('Links should not return HTTP errors', async ({ page }) => {
        const links = page.locator('a[href]');
        const count = await links.count();

        for (let i = 0; i < count; i++) {
            const href = await links.nth(i).getAttribute('href');

            if (!href || href.startsWith('#') ||
                href.startsWith('mailto:') ||
                href.startsWith('tel:') ||
                href.startsWith('javascript:')) {
                continue;
            }

            const url = new URL(href, page.url());

            if (!['http:', 'https:'].includes(url.protocol)) {
                continue;
            }

            const response = await page.request.get(url.href);

            console.log(url.href, response.status());

            expect(response.status()).toBeLessThan(400);
        }
    });

    // Test 8: Take screenshot
    test('Capture website screenshot', async ({ page }) => {
        await page.screenshot({
            path: 'website-screenshot.png',
            fullPage: true
        });
    });

});
