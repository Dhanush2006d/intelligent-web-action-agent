from playwright.sync_api import sync_playwright
from voice_input import listen_command
from intent import detect_intent

WEBSITE_PATH = "file:///ABSOLUTE_PATH/dummy-bank/index.html"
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

    # ---- LOGIN ----
    page.goto(WEBSITE_PATH)
    page.fill("#username", "demo_user")
    page.fill("#password", "demo_pass")
    page.click("#loginBtn")
    page.wait_for_url("**/dashboard.html")
    page.wait_for_selector("#dashboard-title")

    # ---- VOICE COMMAND ----
    command = listen_command()
    intent = detect_intent(command)

    print("Detected intent:", intent)

    # ---- BILL PAYMENT ----
    if intent == "BILL_PAYMENT":
        page.click("text=Bill Payment")
        page.wait_for_selector("#bill-title")
        page.fill("#amount", BILL_AMOUNT)

        print(f"\n⚠️ Confirm bill payment of ₹{BILL_AMOUNT}")
        if input("Type YES to proceed: ").strip() == "YES":
            close_popup_if_any(page)
            page.get_by_role("button", name="Pay Now").click()
            page.wait_for_selector("#success", state="visible", timeout=15000)
            print("Bill payment successful")

    # ---- BUY GOLD ----
    elif intent == "BUY_GOLD":
        page.click("text=Buy Digital Gold")
        page.wait_for_selector("#gold-title")
        page.fill("#amount", GOLD_AMOUNT)
        page.click("text=Buy")
        page.wait_for_selector("#success", state="visible", timeout=15000)
        print("Gold purchase successful")

    # ---- UPDATE PROFILE ----
    elif intent == "UPDATE_PROFILE":
        page.click("text=Update Profile")
        page.wait_for_selector("#profile-title")
        page.fill("#phone", "9876543210")
        page.fill("#address", "Hackathon Street")
        page.click("text=Save")
        page.wait_for_selector("#success", state="visible", timeout=15000)
        print("Profile updated")

    else:
        print("❌ Unknown command")

    input("Press ENTER to close browser...")
    browser.close()
