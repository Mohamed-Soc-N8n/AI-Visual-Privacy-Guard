# 🛡️ AI Visual Privacy & Anti-Shoulder Surfing Guard

A real-time **Computer Vision & Visual Privacy** monitoring system powered by **YOLOv8**, **OpenCV**, and **Streamlit**. Designed to protect sensitive screens in shared workspaces by detecting unauthorized viewers (shoulder surfing) and prohibited mobile phone cameras in real time.

## 🚀 Key Features
- **Anti-Shoulder Surfing Detection:** Continuously monitors the camera feed and triggers a `CRITICAL` alert if more than one person is detected in the frame.
- **Anti-Screen Capture (Phone Detection):** Detects mobile phones raised toward the screen (`HIGH` severity) to prevent unauthorized screen photography.
- **Unattended Screen Warning:** Alerts when the authorized user steps away from the workstation (`0` persons detected).
- **Automated Evidence Capture:** Saves timestamped snapshots of violations inside a local `Evidence/` directory with a configurable cooldown timer to prevent duplicate captures.
- **Structured JSON Event Logging:** Records all detected incidents in `security_events.json` with timestamps, severity levels, and evidence paths.
- **Interactive Dashboard:** Built with Streamlit to provide live video feeds, dynamic confidence sliders, real-time JSON logs, and an evidence gallery.

## 🛠️ Tech Stack
- **Object Detection Model:** YOLOv8 (`yolov8n.pt` - Ultralytics)
- **Video & Image Processing:** OpenCV (`cv2`)
- **Web Dashboard:** Streamlit
- **Language:** Python 3.10+

## ⚙️ Installation & Usage
1. Clone the repository:
   ```bash
   git clone https://github.com/Mohamed-Soc-N8n/AI-Visual-Privacy-Guard.git

   cd AI-Visual-Privacy-Guard
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```
4. Toggle **Activate Camera Guard** from the sidebar to start real-time monitoring.
