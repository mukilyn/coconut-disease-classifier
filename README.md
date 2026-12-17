# Coconut Leaf Disease Classifier (Flask)

Minimalistic Flask web application powered by `hf-hub:ixrbhii/coconut-disease-convnext` (`timm` + `torch`).

## Setup & Run

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   (On macOS/Linux: `python3 -m venv .venv && source .venv/bin/activate`)

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. Start the Flask server:
   ```powershell
   python app.py
   ```

4. Open `http://127.0.0.1:5000` in your browser.
