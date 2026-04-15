import re
from playwright.sync_api import sync_playwright # type: ignore


# 🔹 Extract email from user request
def extract_email(text):
    match = re.search(r'\S+@\S+', text)
    return match.group() if match else "john@company.com"


# 🔹 Check if user exists on dashboard
def user_exists(page, email):
    print("🔍 Checking if the user already exists in the system...")

    page.goto("http://127.0.0.1:5000")
    content = page.content()

    if email in content:
        print(f"✅ Found user with email: {email}")
        return True
    else:
        print(f"⚠️ No user found with email: {email}")
        return False


# 🔹 Create new user
def create_user(page, name, email):
    print("👤 Creating a new user account...")

    page.goto("http://127.0.0.1:5000")
    page.click("text=Create User")

    print(f"✏️ Entering details → Name: {name}, Email: {email}")
    page.fill("input[name='name']", name)
    page.fill("input[name='email']", email)

    page.click("text=Submit")

    print("✅ User successfully created!")


# 🔹 Reset password
def reset_password(page, email):
    print("🔐 Initiating password reset process...")

    page.goto("http://127.0.0.1:5000")
    page.click("text=Reset Password")

    print(f"📧 Entering email: {email}")
    page.fill("input[name='email']", email)

    page.click("text=Reset Password")

    print("✅ Password reset request completed!")


# 🔹 Multi-step intelligent workflow
def handle_multi_step(email):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("\n🤖 Understanding your request...")
        print("🧠 Planning required steps...\n")

        # Step 1: Check user
        if not user_exists(page, email):
            print("➡️ User not found. Proceeding to create a new user...\n")
            create_user(page, "AutoUser", email)
        else:
            print("➡️ User already exists. Skipping creation step.\n")

        # Step 2: Reset password
        print("➡️ Proceeding to reset password...\n")
        reset_password(page, email)

        input("\n🎉 Task completed successfully! Press Enter to close...")
        browser.close()


# 🔹 Handle only user creation
def handle_create(email):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("\n🤖 Processing your request to create a user...\n")
        create_user(page, "John", email)

        input("\n🎉 User creation completed! Press Enter to close...")
        browser.close()


# 🔹 Handle only password reset
def handle_reset(email):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("\n🤖 Processing your password reset request...\n")
        reset_password(page, email)

        input("\n🔐 Password reset completed! Press Enter to close...")
        browser.close()


# 🔹 MAIN AGENT ENTRY POINT
def main():
    print("======================================")
    print("🤖 Welcome to OpsPilot AI Assistant")
    print("💬 Your IT support agent is ready!")
    print("======================================\n")

    user_input = input("You: ").lower()
    email = extract_email(user_input)

    print("\n🤖 Interpreting your request...\n")

    # Decision logic
    if "check" in user_input or "if not" in user_input:
        handle_multi_step(email)

    elif "create" in user_input:
        handle_create(email)

    elif "reset" in user_input:
        handle_reset(email)

    else:
        print("❌ Sorry, I couldn't understand your request. Please try again.")


# 🔹 RUN AGENT
main()