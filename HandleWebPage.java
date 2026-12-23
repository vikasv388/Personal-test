
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.support.ui.*;
import java.time.Duration;
import java.util.List;

public class PageTesting {

    public static void main(String[] args) {

        // 1. Launch Browser
        WebDriver driver = new ChromeDriver();

        try {

            // 2. Maximize Browser
            driver.manage().window().maximize();

            // 3. Set Implicit Wait
            driver.manage().timeouts()
                  .implicitlyWait(Duration.ofSeconds(10));

            // 4. Open Website
            driver.get("https://www.selenium.dev/");

            // 5. Get Page Title
            System.out.println("Title: " + driver.getTitle());

            // 6. Get Current URL
            System.out.println("URL: " + driver.getCurrentUrl());

            // 7. Find Element
            WebElement element = driver.findElement(
                By.cssSelector("a[href='/documentation']")
            );

            // 8. Get Element Text
            System.out.println("Text: " + element.getText());

            // 9. Click Element
            element.click();

            // 10. Explicit Wait
            WebDriverWait wait = new WebDriverWait(
                driver, Duration.ofSeconds(15)
            );

            wait.until(ExpectedConditions.titleContains("Selenium"));

            // 11. Navigate Back
            driver.navigate().back();

            // 12. Navigate Forward
            driver.navigate().forward();

            // 13. Refresh Page
            driver.navigate().refresh();

            // 14. Get All Links
            List<WebElement> links =
                driver.findElements(By.tagName("a"));

            System.out.println("Total Links: " + links.size());

            for (WebElement link : links) {
                System.out.println(link.getText());
            }

            // 15. Check Element Displayed
            System.out.println(
                "Displayed: " + element.isDisplayed()
            );

            // 16. Check Element Enabled
            System.out.println(
                "Enabled: " + element.isEnabled()
            );

            // 17. Take Screenshot
            TakesScreenshot screenshot =
                (TakesScreenshot) driver;

            byte[] image = screenshot.getScreenshotAs(
                OutputType.BYTES
            );

            java.nio.file.Files.write(
                java.nio.file.Paths.get("screenshot.png"),
                image
            );

            System.out.println("Screenshot captured!");

            // 18. Scroll Page
            JavascriptExecutor js =
                (JavascriptExecutor) driver;

            js.executeScript(
                "window.scrollTo(0, document.body.scrollHeight)"
            );

            // 19. Scroll to Top
            js.executeScript("window.scrollTo(0, 0)");

            System.out.println("Testing Completed!");

        } catch (Exception e) {

            System.out.println("Error: " + e.getMessage());

        } finally {

            // 20. Close Browser
            driver.quit();
        }
    }
}
