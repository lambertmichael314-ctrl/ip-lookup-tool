**# IP Intel // Geolocation Toolkit**



A specialized OSINT (Open Source Intelligence) tool designed to perform rapid geographic and network attribution for IP addresses and domain names. This tool aids in security triage by identifying the physical location and ISP of remote hosts.



**## Project Structure**

```text

ip-lookup-tool/

├── app.py                # Intelligence Engine (API Handling)

├── requirements.txt      # Dependencies

├── static/

│   ├── css/style.css     # Tech Slate Intelligence UI

│   └── js/main.js        # API Integration \& Data Rendering

└── templates/

&nbsp;   └── index.html        # Intelligence Dashboard



**Intelligence Capabilities**

* **Geographic Attribution**: Resolves city, region, and country data for specific network nodes.
* **Provider Identification**: Extracts ISP and Organization (ASN) data to differentiate between residential users and data centers (proxies/VPNs).
* **Coordinate Tracking**: Provides latitude and longitude for precise location mapping.
* **Domain Resolution**: Automatically handles hostname-to-IP resolution via the centralized API.



**Setup \& Installation**



Prepare Environment:

├── python -m venv venv

├── source venv/bin/activate  # Windows: venv\\Scripts\\activate

├── pip install -r requirements.txt



Run Intelligence Station:

├── python app.py

&nbsp;	├── *The system operates on Port 5004.*



**Building the Portable Intel Tool**



To package this into a standalone OSINT binary:



Windows Command: pyinstaller --onefile --noconsole --add-data "templates;templates" --add-data "static;static" app.py



**Data Accuracy Note**

Geolocation is based on regional ISP databases and may vary in accuracy. This tool should be used as a preliminary indicator for network attribution.

