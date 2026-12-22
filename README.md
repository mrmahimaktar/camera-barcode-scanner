# Camera Barcode Scanner for Windows

Turn an Android phone camera into a wireless barcode scanner for a Windows PC. Scan a barcode in the mobile browser and type it into the currently focused PC application over your local Wi-Fi. No external scanner, ESP board or paid service is required.

Created by [Mahim Aktar](https://github.com/mrmahimaktar) · [Instagram](https://www.instagram.com/mahim.aktar)

## Features

- Rear-camera scanning using the browser BarcodeDetector API
- Continuous scanning, with repeat suppression until the barcode leaves the view
- Automatic typing into the focused Windows application, optional Enter key
- Scan sound, torch when supported, recent scans and scan count
- Local HTTPS and a temporary six-digit pairing PIN
- No internet required for normal use after installation

## Requirements

- Windows 10 PC with Python 3.11 (64-bit recommended)
- Android phone with a rear camera and a compatible browser (Chrome with BarcodeDetector support)
- Phone and PC on the same trusted local network, with device-to-device access enabled
- Internet for initial Python and dependency installation

Browser support varies. BarcodeDetector is not available on every Android device. Small or damaged barcodes depend on camera focus, lighting and supported formats. The PC typing implementation supports printable ASCII barcodes up to 256 characters. This is not a hardware USB keyboard; the PC program must be running in the signed-in desktop session.

## Installation

### 1. Install Python

1. Visit https://www.python.org/downloads/windows/ and download the Windows installer for Python 3.11 (64-bit for a 64-bit PC).
2. Run the installer. Check **Add Python to PATH** before selecting **Install Now**. Keep pip and the Python launcher enabled if offered.
3. Close and reopen any old Command Prompt windows after installation.

### 2. Download the project

On the GitHub repository page, click **Code > Download ZIP**. Extract the ZIP to a folder such as `C:\CameraBarcode`. Do not run files from inside the ZIP. Open the extracted folder containing `install.bat`.

### 3. Install dependencies

Double-click `install.bat`. It creates a local `.venv` and automatically downloads Flask, PyAutoGUI, cryptography and their dependencies using pip. No manual CMD commands are required. Wait for **Installation complete**. If it fails, check the error in the window, internet access and Python installation. Run the installer again after fixing the problem.

### 4. Start the server

Double-click `start.bat`. Keep the console window open. It displays a phone HTTPS URL and a six-digit pairing PIN. The URL and PIN may change after a restart. If Windows Firewall asks, allow Python only on a trusted **Private** network. Do not expose the port to the internet.

### 5. Trust the local HTTPS certificate on Android

The browser camera API requires a secure context. The first launch creates a local certificate authority in the `certs` folder. This is a local CA, not a public certificate. Installing a CA changes device trust; do this only on your own trusted phone and PC. Some devices or managed phones may not allow it.

1. Copy **only** `certs/camera-ca.cer` to your phone using USB or another trusted transfer method. Never copy or share `ca-key.pem` or `server-key.pem`.
2. On Android, open Settings and look for Security > Encryption & credentials > Install a certificate > CA certificate. Names vary by device. Select `camera-ca.cer` and confirm the system prompts.
3. If your phone blocks user CA certificates, this method may not work on that device. Do not bypass certificate warnings. Remove the installed CA in Android credential settings when no longer needed.

### 6. Connect and scan

1. Connect the phone and PC to the same trusted Wi-Fi/router. Open the HTTPS URL printed in the console in Chrome. If the URL is wrong, check the PC's Wi-Fi IPv4 address with `ipconfig`; VPNs or multiple adapters can affect address selection.
2. Enter the six-digit PIN and tap **Connect**. Tap **Start Camera** and grant camera permission.
3. On the PC, click the desired input field in Notepad, Excel, a browser or your billing software. Keep that field focused while scanning.
4. Place a barcode inside the green guide. The app types it into the focused PC field. Toggle **Press Enter** if needed. Move the barcode out of view before scanning it again.
5. Press **Stop** to stop the camera. Close the console or press Ctrl+C to stop the server.

## Troubleshooting

- **Camera permission or HTTPS error:** verify the printed HTTPS URL and the local CA installation. If the PC IP changes, use the new URL. A new CA is generated if the `certs` folder is deleted; reinstall its certificate if that happens.
- **BarcodeDetector unavailable:** update Chrome and check device compatibility. Browser support is not universal.
- **Phone cannot connect:** check the same network, private firewall permission, guest Wi-Fi isolation, VPN and the printed IP. Do not open the server to the public internet.
- **Nothing types:** ensure the target field has focus and the PC is unlocked. Some elevated applications may reject input from a normal process. Check the console and test with Notepad first.
- **Poor scanning:** clean the lens, improve lighting, hold steady, adjust distance and try the torch. Supported formats depend on the browser.
- **Duplicate scans:** move the barcode out of view before presenting it again. Check the PC field before retrying a failed transfer.

## Project structure

```text
CameraBarcode/
├── server.py             # Local HTTPS server and PC keyboard input
├── templates/index.html  # Mobile camera scanner interface
├── install.bat           # One-click dependency installation
├── start.bat             # Start the local server
├── requirements.txt      # Python dependencies
├── .gitignore            # Excludes local environments and certificates
└── README.md             # Setup and usage guide
```

The `.venv` and `certs` directories are generated locally and must not be committed or shared. Use this tool only on a trusted local network. The PIN is generated on each server start; anyone with access and the PIN can send input to the focused PC window. The Flask development server is intended for local use, not public deployment.

## Credits

Created by [Mahim Aktar](https://github.com/mrmahimaktar) · [Instagram](https://www.instagram.com/mahim.aktar)
