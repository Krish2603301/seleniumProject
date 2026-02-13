def test_google_search(driver):
    driver.get("https://google.com")
    assert "Google" in driver.title
