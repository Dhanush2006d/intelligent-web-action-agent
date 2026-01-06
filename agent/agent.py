from playwright.sync_api import sync_playwright

WEBSITE_PATH = "file:///D:/HackNexa/dummy-bank/index.html"
BILL_AMOUNT = "750"
GOLD_AMOUNT = "1000"

def close_popup_if_any(page):
    try:
        if page.locator("text=Close").is_visible():
            page.click("text=Close")
    except:
        pass

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # ---------- LOGIN ----------
    page.goto(WEBSITE_PATH)
    page.fill("#username", "demo_user")
    page.fill("#password", "demo_pass")
    page.click("#loginBtn")

    page.wait_for_url("**/dashboard.html")
    page.wait_for_selector("#dashboard-title")
    print("Dashboard loaded")

    # ---------- BILL PAYMENT ----------
    page.click("text=Bill Payment")
    page.wait_for_url("**/bill.html")
    page.wait_for_selector("#bill-title")
    page.fill("#amount", BILL_AMOUNT)

    print(f"\n⚠️ Confirm bill payment of ₹{BILL_AMOUNT}")
    if input("Type YES to proceed: ").strip() != "YES":
        print("Bill payment cancelled")
    else:
        close_popup_if_any(page)
        page.get_by_role("button", name="Pay Now").click()
        page.wait_for_selector("#success", state="visible", timeout=15000)
        print("Bill payment successful")

    input("Press ENTER to close browser...")
    browser.close()
