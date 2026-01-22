"""
Day 001: Basic Selenium WebDriver Test - Web Search Automation
Date: 2026-01-22

This program demonstrates fundamental Selenium WebDriver concepts:
- Browser initialization and configuration
- Page navigation
- Element location strategies
- User interaction simulation
- Basic assertions for test validation
- Proper test teardown

Requirements:
    pip install selenium pytest webdriver-manager
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


class TestWebSearch:
    """Test class for web search automation."""

    @pytest.fixture(autouse=True)
    def setup_teardown(self):
        """Setup and teardown for each test."""
        # Configure Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in headless mode
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")

        # Initialize the WebDriver
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(10)
        self.wait = WebDriverWait(self.driver, 15)

        yield  # Test runs here

        # Teardown: Close the browser
        if self.driver:
            self.driver.quit()

    def test_google_search(self):
        """Test Google search functionality."""
        # Navigate to Google
        self.driver.get("https://www.google.com")

        # Verify page title contains Google
        assert "Google" in self.driver.title, "Page title should contain 'Google'"

        # Find the search input field
        search_box = self.wait.until(
            EC.presence_of_element_located((By.NAME, "q"))
        )

        # Enter search query
        search_query = "Selenium Python automation testing"
        search_box.send_keys(search_query)

        # Submit the search
        search_box.send_keys(Keys.RETURN)

        # Wait for search results to load
        self.wait.until(
            EC.presence_of_element_located((By.ID, "search"))
        )

        # Verify search results are displayed
        results = self.driver.find_elements(By.CSS_SELECTOR, "div.g")
        assert len(results) > 0, "Search should return results"

        print(f"Found {len(results)} search results for: {search_query}")

    def test_page_navigation(self):
        """Test basic page navigation."""
        # Navigate to a test page
        self.driver.get("https://www.example.com")

        # Verify we're on the correct page
        assert "Example Domain" in self.driver.title

        # Verify page content
        heading = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        assert heading.text == "Example Domain"

        # Get current URL
        current_url = self.driver.current_url
        assert "example.com" in current_url

        print(f"Successfully navigated to: {current_url}")

    def test_element_interactions(self):
        """Test various element interaction methods."""
        # Navigate to a form page (using httpbin for testing)
        self.driver.get("https://httpbin.org/forms/post")

        # Find and interact with form elements
        customer_name = self.wait.until(
            EC.presence_of_element_located((By.NAME, "custname"))
        )

        # Clear and enter text
        customer_name.clear()
        customer_name.send_keys("Test User")

        # Verify the entered value
        assert customer_name.get_attribute("value") == "Test User"

        # Find and interact with textarea
        comments = self.driver.find_element(By.NAME, "comments")
        comments.send_keys("This is an automated test comment")

        # Verify textarea content
        assert "automated test" in comments.get_attribute("value")

        print("Form interactions completed successfully")


class TestBrowserCapabilities:
    """Test class to demonstrate browser capabilities."""

    @pytest.fixture(autouse=True)
    def setup_teardown(self):
        """Setup and teardown for each test."""
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(10)

        yield

        if self.driver:
            self.driver.quit()

    def test_browser_info(self):
        """Test to retrieve browser information."""
        self.driver.get("https://www.example.com")

        # Get browser capabilities
        capabilities = self.driver.capabilities

        print(f"Browser Name: {capabilities.get('browserName', 'N/A')}")
        print(f"Browser Version: {capabilities.get('browserVersion', 'N/A')}")
        print(f"Platform: {capabilities.get('platformName', 'N/A')}")

        assert capabilities.get('browserName') is not None

    def test_window_management(self):
        """Test browser window management."""
        self.driver.get("https://www.example.com")

        # Get window size
        size = self.driver.get_window_size()
        print(f"Window size: {size['width']}x{size['height']}")

        # Set window size
        self.driver.set_window_size(1024, 768)
        new_size = self.driver.get_window_size()
        assert new_size['width'] == 1024
        assert new_size['height'] == 768

        # Maximize window
        self.driver.maximize_window()
        max_size = self.driver.get_window_size()
        print(f"Maximized window size: {max_size['width']}x{max_size['height']}")


if __name__ == "__main__":
    # Run tests with pytest
    pytest.main([__file__, "-v", "--tb=short"])
