
const { chromium } = require('playwright');

async function automateWebsite() {

    // Launch browser
    const browser = await chromium.launch({
        headless: false,
        slowMo: 300
    });

    const context = await browser.newContext({
        viewport: {
            width: 1366,
            height: 768
        }
    });

    const page = await context.newPage();

    try {

        // STEP 1: Open website
        console.log('Opening website...');

        await page.goto('https://www.saucedemo.com/', {
            waitUntil: 'domcontentloaded'
        });

        // STEP 2: Login
        console.log('Entering login details...');

        await page.locator('#user-name').fill('standard_user');
        await page.locator('#password').fill('secret_sauce');

        await page.locator('#login-button').click();

        // STEP 3: Verify successful login
        await page.locator('.inventory_list').waitFor({
            state: 'visible'
        });

        console.log('Login successful!');

        // STEP 4: Extract product information
        const products = await page.locator('.inventory_item_name').allTextContents();

        console.log('Available Products:', products);

        // STEP 5: Add product to cart
        await page.locator('#add-to-cart-sauce-labs-backpack').click();

        console.log('Product added to cart');

        // STEP 6: Open shopping cart
        await page.locator('.shopping_cart_link').click();

        await page.locator('.cart_item').waitFor({
            state: 'visible'
        });

        // STEP 7: Verify cart
        const cartItems = await page.locator('.inventory_item_name').allTextContents();

        console.log('Cart Items:', cartItems);

        // STEP 8: Take screenshot
        await page.screenshot({
            path: 'shopping-cart.png',
            fullPage: true
        });

        // STEP 9: Navigate back
        await page.goto('https://www.saucedemo.com/inventory.html');

        console.log('Navigation completed');

        // STEP 10: Logout
        await page.locator('#react-burger-menu-btn').click();

        await page.locator('#logout_sidebar_link').click();

        await page.locator('#login-button').waitFor({
            state: 'visible'
        });

        console.log('Logout successful!');

        console.log('Website automation completed successfully.');

    } catch (error) {

        console.error('Automation Error:', error.message);

        await page.screenshot({
            path: 'automation-error.png',
            fullPage: true
        });

    } finally {

        await browser.close();

    }
}

automateWebsite();
