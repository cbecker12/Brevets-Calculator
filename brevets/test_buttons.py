from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest


class TestButtons(unittest.TestCase):
    def setUp(self):
        """Set up the Selenium WebDriver."""
        # Initialize WebDriver (assumes ChromeDriver is installed and in PATH)
        self.driver = webdriver.Chrome()
        self.base_url = "http://localhost:5005"  # Adjust if the app is hosted elsewhere

    def tearDown(self):
        """Tear down the Selenium WebDriver."""
        self.driver.quit()

    def test_submit_button(self):
        """Test the functionality of the submit button."""
        driver = self.driver
        driver.get(self.base_url)

        # Locate table fields and fill in test data
        rows = driver.find_elements(By.CLASS_NAME, "control")
        first_row = rows[0]

        # Fill in the first row
        first_row.find_element(By.NAME, "miles").send_keys("50")
        first_row.find_element(By.NAME, "km").send_keys("80.5")
        first_row.find_element(By.NAME, "location").send_keys("Test Location")
        first_row.find_element(By.NAME, "open").send_keys("2024-01-01T10:00")
        first_row.find_element(By.NAME, "close").send_keys("2024-01-01T15:00")

        # Click the submit button
        submit_button = driver.find_element(By.ID, "submit-btn")
        submit_button.click()

        # Allow some time for the request to process
        time.sleep(2)

        # Verify the success alert (Replace this with specific UI element checks if needed)
        alert_text = driver.switch_to.alert.text
        self.assertIn("Data submitted successfully", alert_text)
        driver.switch_to.alert.accept()

    def test_display_button(self):
        """Test the functionality of the display button."""
        driver = self.driver
        driver.get(self.base_url)

        # Click the display button
        display_button = driver.find_element(By.ID, "display-btn")
        display_button.click()

        # Allow some time for the data to load
        time.sleep(2)

        # Verify that the display area contains expected content
        display_area = driver.find_element(By.ID, "display-area")
        displayed_content = display_area.get_attribute("value")

        # Ensure the displayed content matches expected output
        self.assertIn("50 miles / 80.5 km", displayed_content)
        self.assertIn("Test Location", displayed_content)


if __name__ == "__main__":
    unittest.main()
