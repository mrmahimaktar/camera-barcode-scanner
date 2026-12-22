# Camera Barcode Scanner

Turn your Android smartphone camera into a wireless barcode scanner for your Windows PC.

Scan barcodes using your phone camera and automatically send the scanned data to any active application on your computer through Wi-Fi.

No external barcode scanner, additional hardware, or paid subscription is required.

## Features

- Wireless barcode scanning
- Android camera support
- Windows 10 support
- Real-time barcode data transfer
- Automatic keyboard input
- Continuous barcode scanning
- Optional automatic Enter key
- Scan sound notification
- Camera flashlight support
- Recent scan history
- Secure local HTTPS connection
- PIN-based device pairing
- Automatic dependency installation
- No internet required after installation
- Free and open-source

## Supported Applications

The scanner can type barcode data into any application that accepts keyboard input, including:

- Microsoft Excel
- Notepad
- Google Sheets
- Web browsers
- Inventory management software
- Billing software
- POS applications
- Database entry software

## System Requirements

### Computer

- Windows 10
- Python 3.11 (64-bit recommended)
- Wi-Fi or Ethernet connection

### Smartphone

- Android smartphone
- Rear camera
- Compatible Google Chrome browser with BarcodeDetector support
- Connected to the same local network as the computer

## Installation Guide

### Step 1: Install Python

Download Python from the official website:

https://www.python.org/downloads/windows/

During installation, make sure to select:

- Add Python to PATH
- Install pip

### Step 2: Download the Project

1. Click the green Code button on GitHub.
2. Select Download ZIP.
3. Extract the downloaded ZIP file.
4. Open the extracted CameraBarcode folder.

### Step 3: Install Dependencies

Double-click:

`install.bat`

The installer will automatically:

- Create a Python virtual environment.
- Install Flask.
- Install PyAutoGUI.
- Install Cryptography.
- Install all required dependencies.

Wait until the installation is complete.

An internet connection is required for the initial installation.

### Step 4: Start the Server

Double-click:

`start.bat`

A command window will appear displaying:

- Phone Connection URL
- Pairing PIN

Keep this window open while using the scanner.

If Windows Firewall asks for permission, allow Python on your trusted private network only.

### Step 5: Install the Local CA Certificate

The application uses HTTPS to access the smartphone camera.

After starting the server for the first time:

1. Open the `certs` folder.
2. Copy only `camera-ca.cer` to your Android phone.
3. Open Android Settings.
4. Navigate to Security or Encryption & Credentials.
5. Select Install a Certificate.
6. Select CA Certificate.
7. Install the certificate.

The exact settings may vary depending on your Android device.

Only install this certificate on devices you trust. Some Android devices may restrict user-installed CA certificates.

Never share the private key files.

### Step 6: Connect Your Phone

1. Connect your phone and computer to the same Wi-Fi network.
2. Open Google Chrome on your phone.
3. Enter the HTTPS URL displayed in the server window.
4. Enter the six-digit pairing PIN.
5. Tap Connect.
6. Tap Start Camera.
7. Allow camera permission.

## How to Use

1. Start the server using `start.bat`.
2. Connect your Android phone.
3. Open your desired application on the computer.
4. Click the input field where you want the barcode data.
5. Start the camera scanner on your phone.
6. Place the barcode inside the scanning area.
7. The scanned barcode will automatically appear in the selected input field.

### Automatic Enter Key

Enable the Press Enter option if your application requires an Enter key after each scan.

### Continuous Scanning

You can scan multiple barcodes continuously.

Move the barcode away from the camera before scanning the same barcode again.

### Stop the Scanner

- Tap Stop on your phone.
- Press Ctrl+C in the server window to stop the server.

## Troubleshooting

### Phone Cannot Connect

- Make sure both devices are connected to the same network.
- Check Windows Firewall permissions.
- Verify the displayed IP address.
- Avoid guest Wi-Fi networks with device isolation.

### Camera Is Not Working

- Check browser camera permissions.
- Verify that the local CA certificate is installed.
- Update Google Chrome.
- Check whether the browser supports BarcodeDetector.

### Barcode Is Not Scanning

- Improve the lighting.
- Clean the camera lens.
- Hold the phone steady.
- Adjust the distance between the camera and barcode.

### Barcode Is Not Typing on the Computer

- Make sure the server is running.
- Click the desired input field on the computer.
- Test the scanner using Notepad.
- Make sure the computer is unlocked.

### Installation Failed

- Check your internet connection.
- Verify that Python is installed.
- Make sure Python was added to PATH.
- Run `install.bat` again.

## Project Structure

```text
CameraBarcode/
├── templates/
│   └── index.html
├── server.py
├── install.bat
├── start.bat
├── requirements.txt
├── .gitignore
└── README.md
```

## Privacy and Local Usage

The scanner operates over your local network.

Barcode data is sent directly from your smartphone to your computer.

No cloud server or external barcode database is required.

Use this application only on a trusted local network.

Do not expose the server to the public internet.

## Important Notes

- Browser compatibility may vary.
- BarcodeDetector support is required.
- The server must remain running during scanning.
- The pairing PIN changes when the server restarts.
- Printable ASCII barcode data up to 256 characters is supported.
- Do not upload the generated `certs` or `.venv` folders to GitHub.

## Developer

Created by **Mahim Aktar**

GitHub: https://github.com/mrmahimaktar

## Contributions

Suggestions, improvements, and bug reports are welcome.

If you find this project useful, please consider giving it a star.
