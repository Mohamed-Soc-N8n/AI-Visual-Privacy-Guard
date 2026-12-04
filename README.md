# 🛡️ AI Visual Privacy & Anti-Shoulder Surfing Guard

A real-time **Physical Security & Data Loss Prevention (DLP)** monitoring system powered by **YOLOv8** and **Streamlit**. Designed for Security Operations Centers (SOC) and sensitive workspaces to prevent visual eavesdropping (shoulder surfing) and unauthorized screen photography.

## 🚀 Key Security Features
- **Anti-Shoulder Surfing Detection:** Continuously monitors the workspace and triggers a `CRITICAL` alert if more than one person is detected in the camera's field of view.
- **Anti-Screen Capture (Phone Detection):** Detects mobile phones raised toward the screen (`HIGH` severity) to prevent unauthorized photography of sensitive dashboards or credentials.
- **Unattended Screen Warning:** Alerts when the authorized user leaves the workstation (`0` persons detected).
- **Automated Forensic Evidence Capture:** Saves timestamped snapshots of security violations inside an `Evidence/` directory with a configurable cooldown timer to prevent log flooding.
- **SIEM-Ready JSON Logging:** Outputs structured security events (`security_events.json`) ready for ingestion into SIEM platforms (e.g., Wazuh, Splunk).
- **Interactive Security Dashboard:** Built with Streamlit to provide live video feeds, dynamic sensitivity sliders, real-time JSON alerts, and an evidence gallery.

## 🛠️ Tech Stack
- **Computer Vision & AI:** YOLOv8 (`yolov8n.pt` - Ultralytics)
- **Video Processing:** OpenCV (`cv2`)
- **Frontend Dashboard:** Streamlit
- **Language:** Python 3.10+

## ⚙️ Installation & Usage
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/AI-Visual-Privacy-Guard.git](https://github.com/YOUR_USERNAME/AI-Visual-Privacy-Guard.git)
   cd AI-Visual-Privacy-Guard
