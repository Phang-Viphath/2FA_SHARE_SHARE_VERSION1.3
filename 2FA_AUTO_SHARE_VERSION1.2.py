import os
import sys
import cv2
import time
import pyotp
import base64
import pyautogui
import pyperclip
import pytesseract
import numpy as np
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox
from selenium import webdriver
from cryptography.fernet import Fernet
from PIL import Image, ImageFilter, ImageOps
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC
from tkinter import filedialog, StringVar, messagebox, PhotoImage
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException

def resource_path(relative_path):
    """Get the absolute path to the resource (handles PyInstaller)."""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

image_path = resource_path("IMG/facebook.png")

def validate_license_key(key):
    valid_keys = {
        "Viphath.Kh-12345", "Viphath.Kh-67890", "Viphath.Kh-ABCDE", "Viphath.Kh-FGHIJ",
        "12345-Viphath.Kh", "67890-Viphath.Kh", "ABCDE-Viphath.Kh", "FGHIJ-Viphath.Kh",
        "12345-Viphath.Kh-ABCDE", "67890-Viphath.Kh-FGHIJ", "ABCDE-Viphath.Kh-12345",
        "FGHIJ-Viphath.Kh-67890", "12345-ABCDE-Viphath.Kh", "67890-FGHIJ-Viphath.Kh",
        "ABCDE-12345-Viphath.Kh", "FGHIJ-67890-Viphath.Kh", "12345-ABCDE-Viphath.Kh-FGHIJ",
        "67890-FGHIJ-Viphath.Kh-ABCDE", "ABCDE-12345-Viphath.Kh-FGHIJ", "FGHIJ-67890-Viphath.Kh-ABCDE",
        "12345-ABCDE-FGHIJ-Viphath.Kh", "67890-FGHIJ-ABCDE-Viphath.Kh", "ABCDE-12345-FGHIJ-Viphath.Kh",
        "FGHIJ-67890-ABCDE-Viphath.Kh"
    }
    return key in valid_keys

def prompt_license_key():
    """Prompt user to enter a license key."""
    def on_submit():
        nonlocal key
        entered_key = key_var.get().strip()
        if validate_license_key(entered_key):
            key = entered_key
            license_window.destroy()
        else:
            messagebox.showerror("Invalid Key", "The license key entered is invalid.")
            key_var.set("")  # Clear the entry field for a new attempt

    def paste_from_clipboard():
        """Paste the clipboard content into the entry field."""
        try:
            clipboard_content = license_window.clipboard_get()
            key_var.set(clipboard_content.strip())
        except Exception as e:
            messagebox.showerror("Error", f"Could not paste from clipboard: {e}")

    key = None
    license_window = tk.Toplevel()
    license_window.title("Developed by: {Phath}")
    license_window.geometry("400x210")
    license_window.resizable(False, False)
    license_window.configure(bg="#2C3E50")  # Set background color
    # Get screen dimensions
    screen_width = license_window.winfo_screenwidth()
    screen_height = license_window.winfo_screenheight()

    # Calculate position to center the window
    window_width = 400
    window_height = 210
    position_window_X = (screen_width - window_width) // 2
    position_window_Y = (screen_height - window_height) // 2

    # Set the window geometry
    license_window.geometry(f"{window_width}x{window_height}+{position_window_X}+{position_window_Y}")
    
    # Set application icon
    try:
        icon_path = resource_path("IMG/facebook.png")
        app_icon = PhotoImage(file=icon_path)
        license_window.iconphoto(False, app_icon)  # Set icon for the license window
    except Exception as e:
        print(f"Error setting application icon: {e}")
    
    license_window.grab_set()
    
    # UI components
    tk.Label(license_window, text="Please Enter Your License Key", font=("Arial", 12, "bold"), bg="#2C3E50", fg="white").pack(pady=10)
    
    key_var = StringVar()
    entry = tk.Entry(license_window, textvariable=key_var, width=30, font=("Arial", 10))
    entry.pack(pady=5)
    entry.focus_set()

    tk.Button(license_window, text="Submit", command=on_submit, bg="green", fg="white", font=("Arial", 10), width=15).pack(pady=5)
    tk.Button(license_window, text="Paste Key", command=paste_from_clipboard, bg="blue", fg="white", font=("Arial", 10), width=15).pack(pady=5)

    tk.Label(license_window, text="Telegram: {0963612863} FB: {Phath}", font=("Arial", 9), bg="#2C3E50", fg="green").pack(pady=10)
    license_window.mainloop()
    return key

def check_license():
    """Check if a valid license key is present."""
    key = None
    try:
        with open("license.key", "r") as file:
            key = file.read().strip()
    except FileNotFoundError:
        pass

    if not key or not validate_license_key(key):
        key = prompt_license_key()
        if not key:
            sys.exit("License validation failed.")

        with open("license.key", "w") as file:
            file.write(key)

# Paths to the PNG button images (use absolute paths)
button_images = {
    "2FA_button_1": "IMG/button_2FA1.png",  # Replace with the correct absolute path
    "2FA_button_2": "IMG/button_2FA2.png",  # Replace with the correct absolute path
    "2FA_button_3": "IMG/button_2FA3.png",
    "continue_button_1": "IMG/button_Continue1.png",  # Replace with the correct absolute path
    "continue_button_2": "IMG/button_Continue2.png",  # Replace with the correct absolute path
    "share_button_1": "IMG/button_share1.png",  # Path to "Share" button PNG 1ton PNG 2
    "share_button_2": "IMG/button_share2.png",  # Path to "Share" but
    "button_share_3": "IMG/button_share3.png",  # Path to "Share" button PNG 3
    "share_button_4": "IMG/button_share4.png",  # Path to "Share" button PNG 4
    "button_share_5": "IMG/button_share5.png",
    "button_share_6": "IMG/button_share6.png",
    "button_Friends": "IMG/button_Friends.png",
    "button_public": "IMG/button_public.png",
    "button_public1": "IMG/button_public1.png",
    "button_done": "IMG/button_done.png",
    "Authentication_app": "IMG/Authentication_app.png",  # Path to the "Authentication app" option PNG
    "caption_input": "IMG/caption_input.png"  # Path to the caption input field PNG
}

CREDENTIALS_FILE = "accounts.txt"

def save_account(email, password, two_fa):
    """
    Save an account's credentials to a text file.
    Each account is stored on a separate line in the format: email,password,2fa
    """
    try:
        with open(CREDENTIALS_FILE, "a") as file:
            file.write(f"{email},{password},{two_fa}\n")
        print(f"Account for {email} saved successfully.")
    except Exception as e:
        print(f"Error saving account: {str(e)}")

def load_accounts():
    """
    Load all accounts from the text file.
    Returns a list of accounts where each account is a dictionary with keys 'email', 'password', and '2fa'.
    """
    accounts = []
    try:
        if not os.path.exists(CREDENTIALS_FILE):
            print("No saved accounts found.")
            return accounts

        with open(CREDENTIALS_FILE, "r") as file:
            lines = file.readlines()
        
        for line in lines:
            email, password, two_fa = line.strip().split(",")
            accounts.append({"email": email, "password": password, "2fa": two_fa})

        print("Accounts loaded successfully.")
    except Exception as e:
        print(f"Error loading accounts: {str(e)}")
    return accounts

# Function definitions (same as in your provided code)

def validate_2fa_secret(secret):
    try:
        base64.b32decode(secret.replace(" ", ""), casefold=True)
        return True
    except Exception as e:
        print(f"Invalid 2FA secret: {str(e)}")
        return False

def get_2fa_code(secret):
    try:
        totp = pyotp.TOTP(secret.replace(" ", ""))
        return totp.now()
    except Exception as e:
        print(f"Error generating 2FA code: {str(e)}")
        return None

def size_chrome(width=400, height=830, custom_prefs=None):
    try:
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        prefs = {
            "profile.default_content_setting_values.notifications": 2,
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
        if custom_prefs:
            prefs.update(custom_prefs)
        options.add_experimental_option("prefs", prefs)
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        driver.set_window_size(width, height)
        return driver
    except Exception as e:
        print(f"Error while setting up Chrome: {str(e)}")
        return None
    
def locate_and_click(image_path, confidence=0.8, retries=3):
    """
    Locate an image on the screen using OpenCV and PyAutoGUI, then click it.

    Args:
        image_path (str): Path to the image file.
        confidence (float): Confidence level for matching (default is 0.8).
        retries (int): Number of retry attempts if the image is not found.

    Returns:
        bool: True if the image was found and clicked, False otherwise.
    """
    for attempt in range(retries):
        try:
            # Take a screenshot of the screen
            screen = pyautogui.screenshot()
            screen = cv2.cvtColor(np.array(screen), cv2.COLOR_RGB2BGR)  # Convert to BGR

            # Read the template image
            template = cv2.imread(image_path, cv2.IMREAD_COLOR)  # Ensure it's in color (BGR)

            # Check if the template is valid
            if template is None:
                raise ValueError(f"Template image not found at {image_path}")

            # Perform template matching
            result = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)

            # Find the best match
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

            if max_val >= confidence:
                # Calculate the center of the matched region
                template_height, template_width = template.shape[:2]
                center_x = max_loc[0] + template_width // 2
                center_y = max_loc[1] + template_height // 2

                # Click the center of the matched region
                pyautogui.click(center_x, center_y)
                print(f"Clicked on the image: {image_path}")
                return True
            else:
                print(f"Attempt {attempt + 1}: Image not found: {image_path} with confidence {max_val:.2f}")
        except Exception as e:
            print(f"Error locating and clicking the image on attempt {attempt + 1}: {str(e)}")

    print(f"Failed to locate and click the image after {retries} attempts: {image_path}")
    return False
# Specify Tesseract location
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# List of possible XPaths for CAPTCHA elements
xpaths = [
    "//img[contains(@src, 'captcha')]",
    "//img[@alt='captcha']",
    "//img[contains(@class, 'captcha')]",
    "//input[@name='captcha_response']",
    "//input[contains(@name, 'captcha')]",
    "//textarea[contains(@name, 'captcha')]",
    "//div[contains(@class, 'captcha')]",
    "//div[contains(@id, 'captcha')]"
]

def solve_captcha(driver):
    try:
        # Try finding the CAPTCHA image dynamically using the xpaths list
        captcha_image_element = None
        for xpath in xpaths:
            try:
                captcha_image_element = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, xpath))
                )
                print(f"Found CAPTCHA element using XPath: {xpath}")
                break
            except Exception:
                continue

        if not captcha_image_element:
            print("No CAPTCHA image element found.")
            return None
        
        # Take a screenshot of the entire page
        screenshot_path = "screenshot.png"
        driver.save_screenshot(screenshot_path)
        
        # Get CAPTCHA image location and size
        location = captcha_image_element.location
        size = captcha_image_element.size
        
        # Define the bounding box for cropping
        left = int(location['x'])
        top = int(location['y'])
        right = int(left + size['width'])
        bottom = int(top + size['height'])
        
        # Open the screenshot and crop the CAPTCHA image
        image = Image.open(screenshot_path)
        captcha_image = image.crop((left, top, right, bottom))
        captcha_path = "captcha_cropped.png"
        captcha_image.save(captcha_path)

        # Use Tesseract to extract text from the cropped CAPTCHA image
        captcha_text = pytesseract.image_to_string(captcha_image, config="--psm 8 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789")
        print(f"Detected CAPTCHA Text: {captcha_text}")
        return captcha_text.strip()
    except Exception as e:
        print(f"Error solving CAPTCHA: {str(e)}")
        return None

def login_to_facebook(driver, email, password):
    try:
        driver.get("https://www.facebook.com/login")
        
        # Enter email
        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "email"))
        )
        email_input.send_keys(email)
        
        # Enter password
        password_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "pass"))
        )
        password_input.send_keys(password)
        password_input.send_keys(Keys.RETURN)
        
        # Handle CAPTCHA
        time.sleep(3)
        captcha_text = solve_captcha(driver)
        
        if captcha_text:
            # Try finding the CAPTCHA input field dynamically using the xpaths list
            captcha_input = None
            for xpath in xpaths:
                try:
                    captcha_input = WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, xpath))
                    )
                    print(f"Found CAPTCHA input using XPath: {xpath}")
                    break
                except Exception:
                    continue

            if not captcha_input:
                print("No CAPTCHA input field found.")

            captcha_input.send_keys(captcha_text)
            captcha_input.send_keys(Keys.RETURN)
            time.sleep(10)
        
        return True
    except Exception as e:
        print(f"Error during login: {str(e)}")
        return False

def handle_2fa(driver, secret):
    """
    Handle the Two-Factor Authentication (2FA) process.
    """
    try:
        # Step 1: Validate the 2FA secret
        if not validate_2fa_secret(secret):
            print("Invalid 2FA secret.")
            return False

        # Generate the 2FA code
        two_fa_code = get_2fa_code(secret)
        if not two_fa_code:
            print("Failed to generate 2FA code.")
            return False
        print(f"Generated 2FA code: {two_fa_code}")
        
        time.sleep(3)  # Optional delay before entering the code 
           
        # Step 2: Locate and click the "2FA Continue" button
        print("Locating and clicking the '2FA Continue' button...")
        if not locate_and_click(button_images["2FA_button_1"]):
            if not locate_and_click(button_images["2FA_button_3"]):
                if not locate_and_click(button_images["2FA_button_2"]):
                    print("Failed to locate and click the '2FA Continue' button.")
                    return False
            
        time.sleep(2)  # Optional delay before entering the code
        
        # Step 3: Select the "Authentication app" option
        print("Selecting the 'Authentication app' option...")
        try:
            auth_option = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.XPATH, '//*[@id=":r5:"]/div/div[1]'))
            )
            auth_option.click()
            print("Selected 'Authentication app' option.")
        except Exception as e:
            print(f"Error selecting 'Authentication app' option: {str(e)}")
            return False
        
        time.sleep(3)  # Optional delay before entering the code
        
        # Step 4: Locate and click the "Continue" button
        print("Locating and clicking the 'Continue' button...")
        if not locate_and_click(button_images["continue_button_1"]):
            if not locate_and_click(button_images["continue_button_2"]):
                print("Failed to locate and click the 'Continue' button.")
                return False

        # Step 2: Define multiple XPaths for the 2FA input field
        two_fa_xpaths = [
            '//input[contains(@type, "text")]',  # General text input
            '//input[@name="approvals_code"]',  # Facebook specific input field
            '//input[@aria-label="Enter code"]',  # Accessible input field
            '//input[@placeholder="Enter your code"]'  # Placeholder-based selector
        ]

        # Step 3: Locate the 2FA input field
        two_fa_input = None
        print("Checking for iframes...")
        iframes = driver.find_elements(By.TAG_NAME, "iframe")
        if iframes:
            print(f"Found {len(iframes)} iframes. Switching to the first iframe.")
            driver.switch_to.frame(iframes[0])  # Switch to the first iframe

        for xpath in two_fa_xpaths:
            try:
                print(f"Trying XPath: {xpath}")
                two_fa_input = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, xpath))
                )
                print(f"Located 2FA input field using XPath: {xpath}")
                break
            except Exception as e:
                print(f"Failed to locate 2FA input field with XPath: {xpath}. Error: {str(e)}")

        if not two_fa_input:
            print("Unable to locate 2FA input field using all provided XPaths.")
            return False

        # Step 4: Input the 2FA code
        print(f"Entering the 2FA code: {two_fa_code}")
        two_fa_input.clear()
        two_fa_input.send_keys(two_fa_code)

        # Step 5: Return to main content if switched to iframe
        if iframes:
            driver.switch_to.default_content()
        
        time.sleep(2)  # Optional delay before clicking the "Continue" button
        
        # Step 6: Click the "Continue" button after entering the code
        print("Locating and clicking the 'Continue' button after 2FA input...")
        if not locate_and_click(button_images["continue_button_1"]):
            if not locate_and_click(button_images["continue_button_2"]):
                print("Failed to locate and click the 'Continue' button after 2FA input.")
                return False
            
        time.sleep(2)  # Optional delay before clicking the "Always confirm it's me" button
        
        # Optional: Handle the "Always confirm it's me" button
        try:
            print("Looking for 'Always confirm it's me' button...")
            confirm_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//span[contains(text(), "Always confirm it’s me")]'))
            )
            confirm_button.click()
            print("Clicked on the 'Always confirm it’s me' button.")
        except Exception as e:
            print(f"Error locating or clicking 'Always confirm it’s me' button: {str(e)}")

        print("Successfully completed the 2FA process.")
        return True

    except Exception as e:
        print(f"Error handling 2FA: {str(e)}")
        return False

def save_current_credentials():
    """
    Save the currently entered credentials via a button.
    """
    email = email_entry.get()
    password = password_entry.get()
    two_fa = two_fa_entry.get()

    if not email or not password or not two_fa:
        messagebox.showwarning("Input Error", "Please fill in all fields before saving.")
        return

    save_account(email, password, two_fa)
    messagebox.showinfo("Success", "Credentials saved successfully.")

def load_saved_credentials():
    """
    Load all saved accounts from the text file and display them in the GUI.
    """
    accounts = load_accounts()
    if not accounts:
        messagebox.showwarning("No Data", "No saved accounts found.")
        return

    # Clear the existing listbox
    accounts_listbox.delete(0, tk.END)

    # Add accounts to the listbox
    for account in accounts:
        accounts_listbox.insert(tk.END, account["email"])

    messagebox.showinfo("Success", f"Loaded {len(accounts)} accounts.")
    
def watch_video(driver, video_url, watch_time=5):
    try:
        driver.get(video_url)
        print(f"Navigated to video URL: {video_url}")
        video_player = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.TAG_NAME, "video"))
        )
        print("Found the video player.")
        try:
            video_player.click()
            print("Clicked on the video player to start playing.")
        except Exception as e:
            print(f"Video may already be playing: {str(e)}")
        print(f"Watching the video for {watch_time} seconds...")
        time.sleep(watch_time)
        print("Finished watching the video.")
        return True
    except Exception as e:
        print(f"Error watching the video: {str(e)}")
        return False
    
def share_content(driver, content_url, caption):
    """
    Share a video using multiple XPaths to locate the "Share" button.
    """
    xpaths = [
        '/html/body/div[1]/div/div[1]/div/div[3]/div/div/div[1]/div[1]/div[2]/div/div[2]/div[1]/div[3]/div/div/div/div/div[1]/div/div[4]/div[1]/div[2]/span',
        '//*[text()="Share"]',
        '//button[contains(@class, "share")]',
        '//div[@aria-label="Share"]',
        '//span[text()="Share"]'
    ]

    try:
        driver.get(content_url)
        print(f"Navigated to content URL: {content_url}")
        
        time.sleep(3)  # Optional: Add a delay before sharing the video
        
        for xpath in xpaths:
            try:
                # Wait for the Share button to be clickable
                share_button = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.XPATH, xpath))
                )
                # Step 6: Click the "Continue" button after entering the code
                print("Locating and clicking the 'share' button after 2FA input...")
                if not locate_and_click(button_images["button_share_3"]):
                    if not locate_and_click(button_images["button_share_5"]):
                        print("Failed to locate and click the 'share' button after 2FA input.")
                                            # Step 6: Click the "Continue" button after entering the code
                share_button.click()
                
                print("Locating and clicking the 'Friends' button after 2FA input...")
                if not locate_and_click(button_images["button_Friends"]):
                    print("Failed to locate and click the 'Friends' button after 2FA input.")
                    
                                            # Step 6: Click the "Continue" button after entering the code
                print("Locating and clicking the 'public'")
                if not locate_and_click(button_images["button_public"]):
                    if not locate_and_click(button_images["button_public1"]):
                        print("Failed to locate and click the 'publlic'")
                    
                                            # Step 6: Click the "Continue" button after entering the code
                print("Locating and clicking the 'done'")
                if not locate_and_click(button_images["button_done"]):
                    print("Failed to locate and click the 'done'")
                    
                print(f"Clicked the Share button using XPath: {xpath}")
                break  # Exit loop if the button is successfully clicked
            except Exception as e:
            
                time.sleep(3)  # Optional: Add a delay before entering the caption
        # List of XPath variants
        xpaths = [
            '(//div[@contenteditable="true"])[2]',
            '(//div[@contenteditable="true"])[1]',
            '//div[@class="parent-class"]//div[@contenteditable="true"]',
            '//div[text()="Write a comment…"]',
            '//div[contains(@contenteditable, "true")]',
            '//div[@contenteditable="true"]'
        ]

        try:
            print("Waiting for the caption input area...")
            caption_input = None

            # Iterate through XPath variants until one works
            for xpath in xpaths:
                try:
                    print(f"Trying XPath: {xpath}")
                    caption_input = WebDriverWait(driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, xpath))
                    )
                    if caption_input:  # If found, stop further attempts
                        print(f"Element found using XPath: {xpath}")
                        break
                except TimeoutException:
                    print(f"Timeout: Could not find element using XPath: {xpath}")
            
            if not caption_input:
                raise TimeoutException("No valid XPath located the caption input area.")

            # Ensure the element is visible and scroll into view
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", caption_input)

            # Attempt interaction
            try:
                caption_input.click()
            except ElementClickInterceptedException:
                print("Element click intercepted. Retrying after small delay...")
                WebDriverWait(driver, 5).until(
                    EC.staleness_of(caption_input)
                )
                caption_input = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.XPATH, xpath))
                )
                caption_input.click()

            # Clear and send the caption
            caption_input.clear()
            caption_input.send_keys(caption)
            print(f"Caption entered: {caption}")

            time.sleep(3)  # Optional: Add a delay before clicking the "Share Now" button
                
            # Step 6: Locate and click the "Continue" button
            print("Finding and clicking the 'Share' button...")
            if not locate_and_click(button_images["share_button_1"]):
                if not locate_and_click(button_images["share_button_2"]):
                    if not locate_and_click(button_images["share_button_4"]):
                        if not locate_and_click(button_images["share_button_6"]):
                            print("Failed to locate and click the 'Share' button.")
                            return False
                
        except TimeoutException:
            print("Error: Timeout waiting for the caption input area.")
        except Exception as e:
            print(f"Error interacting with the caption input: {e}")

                
            # Optionally: wait for the share options to appear
            time.sleep(5)
            print("Video shared successfully!")
        return True
    except Exception as e:
        print(f"Error sharing the video: {str(e)}")
        return False

def process_all_accounts():
    """
    Process all accounts sequentially.
    Opens a Chrome instance for each account, processes it, and closes it before moving to the next.
    """
    accounts = load_accounts()
    if not accounts:
        messagebox.showinfo("No Accounts", "No saved accounts to process.")
        return

    for index, account in enumerate(accounts):
        email = account["email"]
        password = account["password"]
        two_fa = account["2fa"]

        # Highlight the account being processed
        accounts_listbox.selection_clear(0, tk.END)
        accounts_listbox.selection_set(index)
        accounts_listbox.activate(index)

        # Log in the listbox (optional)
        accounts_listbox.itemconfig(index, {'bg': 'yellow'})
        root.update_idletasks()

        try:

            # Initialize browser
            driver = size_chrome(400, 820)
            if not driver:
                raise Exception(f"Failed to initialize Chrome for {email}")

            # Login to Facebook
            if not login_to_facebook(driver, email, password):
                raise Exception(f"Failed to log in to Facebook for {email}")

            # Handle 2FA
            if not handle_2fa(driver, two_fa):
                raise Exception(f"Failed to complete 2FA process for {email}")

            # # Watch video
            video_url = video_entry.get()
            # if not watch_video(driver, video_url, watch_time=5):
            #     raise Exception(f"Failed to watch the video for {email}")

            # Share video
            caption = caption_entry.get()
            if not share_content(driver, video_url, caption):
                raise Exception(f"Failed to share content for {email}")

            time.sleep(5)
            # Mark as processed successfully
            accounts_listbox.itemconfig(index, {'bg': 'blue'})
            print(f"Successfully processed account: {email}")
        except Exception as e:
            print(f"Error processing account {email}: {str(e)}")
            messagebox.showerror("Error", f"Error processing account {email}: {str(e)}")
            accounts_listbox.itemconfig(index, {'bg': 'red'})

        finally:
            if 'driver' in locals() and driver:
                driver.quit()

    messagebox.showinfo("Done", "Finished processing all accounts.")

if __name__ == "__main__":
    check_license()

# Create the Tkinter GUI
root = tk.Tk()
root.title("Developed by: {Phath}")
root.geometry("670x490")
root.resizable(False, False)

# Get screen dimensions
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Calculate position for top-right corner
position_X = screen_width - 690  # Align to the right edge
position_Y = 8  # Align to the top edge

# Set the geometry with the new position
root.geometry(f"670x490+{position_X}+{position_Y}")

    # Application icon
try:
    root.iconphoto(True, PhotoImage(file=resource_path("IMG/facebook.png")))
except Exception as e:
    print(f"Error setting application icon: {e}")

# # Set window icon (use .ico file)
# root.iconbitmap("IMG/facebook.ico")  # Replace 'icon.ico' with your actual .ico file

# # Display a header image
# header_image = Image.open("IMG/me1.png")  # Replace with your larger image file
# header_image = header_image.resize((200, 480), Image.LANCZOS)  # Adjust dimensions
# header_tk = ImageTk.PhotoImage(header_image)

# # Add the header image
# header_label = tk.Label(root, image=header_tk, bg="#2C3E50")
# header_label.place(x=0, y=0)

# Display .png logo in the window (not as the actual icon)
icon = Image.open("IMG/telegram.png")  # Replace 'icon.png' with your actual file name
icon = icon.resize((102, 102), Image.LANCZOS)  # Resize if needed
icon_tk = ImageTk.PhotoImage(icon)

# Add the image to the window
icon_label = tk.Label(root, image=icon_tk, bg="#2C3E50")
icon_label.place(x=110, y=340)

icon1 = Image.open("IMG/facebook.png")
icon1 = icon1.resize((80, 80), Image.LANCZOS)
icon_tk1 = ImageTk.PhotoImage(icon1)

icon_label1 = tk.Label(root, image=icon_tk1, bg="#2C3E50")
icon_label1.place(x=300, y=350)

# Load icons (make sure you have the icons in the correct directory or specify the full path)
save_icon = PhotoImage(file="IMG/save.png")  # Replace with your icon path
load_icon = PhotoImage(file="IMG/load copy.png")  # Replace with your icon path
paste_icon = PhotoImage(file="IMG/past copy.png")  # Replace with your icon path
process_icon = PhotoImage(file="IMG/process.png")  # Replace with your icon path

# Resize icons to 20x20 pixels
save_icon = save_icon.subsample(40, 40)
load_icon = load_icon.subsample(100, 100)
paste_icon = paste_icon.subsample(35, 35)
process_icon = process_icon.subsample(45, 45)

# Load icons (make sure to adjust the file paths or provide full paths)
email_icon = PhotoImage(file="IMG/Gmail.png").subsample(20, 20)  # Adjust size if needed
password_icon = PhotoImage(file="IMG/password.png").subsample(45, 50)  # Adjust size if needed
two_fa_icon = PhotoImage(file="IMG/2FA.png").subsample(24, 20)  # Adjust size if needed
video_icon = PhotoImage(file="IMG/URL.png").subsample(20, 20)  # Adjust size if needed
caption_icon = PhotoImage(file="IMG/caption.png").subsample(55, 50)  # Adjust size if needed

# Set the background color for the root window
bg_color = "#2C3E50"  # Example: Dark blue-gray

root.configure(bg=bg_color)

# Title Label
tk.Label(root, text="Facebook Auto-Share Tool", bg=bg_color, fg="#FFD700").place(x=150, y=10)  # Gold text

# Accounts Listbox
accounts_listbox = tk.Listbox(root, width=23, height=20, bg="#34495E", fg="#00FF00")  # Green text
accounts_listbox.place(x=460, y=40)

# Save account button
save_account_button = tk.Button(
    root, text="  Save", command=save_current_credentials, bg="#E67E22", fg="#FFFFFF", image=save_icon, compound="left",
    width=100, height=30, relief="groove"
)
save_account_button.place(x=60, y=240)

# Load accounts button
load_accounts_button = tk.Button(
    root, text="  Load", command=load_saved_credentials, bg="#C0392B", fg="#FFFFFF", image=load_icon, compound="left",
    width=100, height=30, relief="groove"
)
load_accounts_button.place(x=199, y=240)

# Video URL input
tk.Label(root, text="   URL :", bg=bg_color, fg="#FF69B4", image=video_icon, compound="left").place(x=20, y=154)  # Pink text
video_entry = tk.Entry(root, width=40, bg="#34495E", fg="#00CED1")  # Turquoise text
video_entry.place(x=120, y=160)

# Paste URL button
paste_url_button = tk.Button(
    root, text="  Paste URL", command=lambda: video_entry.insert(0, pyperclip.paste()), bg="#27AE60", fg="#FFFFFF", image=paste_icon, compound="left",
    width=100, height=30, relief="groove"
)
paste_url_button.place(x=336, y=240)

# Caption input
tk.Label(root, text="Caption :", bg=bg_color, fg="#FF4500", image=caption_icon, compound="left").place(x=20, y=194)  # OrangeRed text
caption_entry = tk.Entry(root, width=40, bg="#34495E", fg="#1E90FF")  # DodgerBlue text
caption_entry.place(x=120, y=200)

# Process all accounts button
process_accounts_button = tk.Button(
    root, text="  Process", command=process_all_accounts, bg="#2980B9", fg="#FFFFFF", image=process_icon, compound="left",
    width=100, height=30, relief="groove"
)
process_accounts_button.place(x=199, y=290)

# Telegram and Facebook info label
tk.Label(
    root, text="Telegram:{ 0963612863 }          Facebook:{ Phath }", bg=bg_color, fg="#7FFF00"  # BlueViolet text
).place(x=80, y=450)

# Email input
tk.Label(root, text="Email :", bg=bg_color, fg="#7FFF00", image=email_icon, compound="left").place(x=15, y=34)  # Chartreuse text
email_entry = tk.Entry(root, width=40, bg="#34495E", fg="#FFD700")  # Gold text
email_entry.place(x=120, y=40)

# Password input
tk.Label(root, text="  Pass :", bg=bg_color, fg="#DC143C", image=password_icon, compound="left").place(x=15, y=74)  # Crimson text
password_entry = tk.Entry(root, width=40, show="*", bg="#34495E", fg="#ADFF2F")  # GreenYellow text
password_entry.place(x=120, y=80)

# 2FA Secret input
tk.Label(root, text="    2FA :", bg=bg_color, fg="#FF6347", image=two_fa_icon, compound="left").place(x=20, y=114)  # Tomato text
two_fa_entry = tk.Entry(root, width=40, bg="#34495E", fg="#8B0000")  # DarkRed text
two_fa_entry.place(x=120, y=120)

# Run the application
root.mainloop()