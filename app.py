from datetime import datetime
import glob
import json
import os
import cv2
import streamlit as st
from ultralytics import YOLO

# إعدادات الصفحة
st.set_page_config(page_title="AI Privacy & SOC Screen Guard", layout="wide")
st.title("🛡️ AI Visual Privacy & Anti-Shoulder Surfing Guard")
st.markdown(
    "Real-time Physical Security & Data Loss Prevention (DLP) powered by"
    " **YOLOv8**"
)

# إنشاء مجلدات الأدلة والسجلات
os.makedirs("Evidence", exist_ok=True)
LOG_FILE = "security_events.json"


# تحميل موديل YOLOv8 الخفيف
@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")


yolo_model = load_model()


# دالة تسجيل الأحداث الأمنية بصيغة JSON
def log_security_event(event_type, severity, details, image_path):
    event = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "event_type": event_type,
        "severity": severity,
        "details": details,
        "evidence_image": image_path,
    }
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            try:
                logs = json.load(f)
            except json.JSONDecodeError:
                logs = []
    logs.insert(0, event)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=4)


# القائمة الجانبية للتحكم
st.sidebar.header("⚙️ Security Controls")
run_guard = st.sidebar.toggle("Activate Camera Guard", value=False)
cooldown_sec = st.sidebar.slider("Alert Cooldown (Seconds)", 3, 15, 5)
phone_conf = st.sidebar.slider("Phone Detection Sensitivity", 0.25, 0.70, 0.35)
person_conf = st.sidebar.slider("Person Detection Sensitivity", 0.45, 0.85, 0.60)

st.sidebar.markdown("---")
if st.sidebar.button("🗑️ Clear Logs & Evidence"):
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
    for img in glob.glob("Evidence/*.jpg"):
        os.remove(img)
    st.sidebar.success("All logs and evidence cleared!")
    st.rerun()

# تقسيم الشاشة الرئيسية
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📹 Live Security Feed")
    frame_placeholder = st.empty()
    status_placeholder = st.empty()

with col2:
    st.subheader("🚨 Recent Security Alerts (SIEM JSON)")
    logs_placeholder = st.empty()


def display_logs():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            try:
                logs = json.load(f)
            except json.JSONDecodeError:
                logs = []
        if logs:
            logs_placeholder.json(logs[:4])
        else:
            logs_placeholder.info("No security incidents recorded yet.")
    else:
        logs_placeholder.info("No security incidents recorded yet.")


display_logs()

# تشغيل المراقبة الحية
if run_guard:
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    last_alert_time = 0

    while run_guard and cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            st.error("Failed to access webcam.")
            break

        # تشغيل YOLO بحساسية منخفضة للموبايل لالتقاطه من أي زاوية، وفلترة الأشخاص بدقة
        min_conf = min(phone_conf, person_conf)
        yolo_results = yolo_model(
            frame, classes=[0, 67], conf=min_conf, verbose=False
        )

        person_count = 0
        phone_detected = False

        for r in yolo_results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                if cls_id == 0 and conf >= person_conf:  # Person
                    person_count += 1
                    color = (0, 255, 0) if person_count == 1 else (0, 165, 255)
                    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                    cv2.putText(
                        frame,
                        f"Person ({conf:.2f})",
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        color,
                        2,
                    )

                elif cls_id == 67 and conf >= phone_conf:  # Cell phone
                    phone_detected = True
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
                    cv2.putText(
                        frame,
                        f"PROHIBITED PHONE ({conf:.2f})",
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 0, 255),
                        2,
                    )

        # تقييم الحالة الأمنية وتحديث الشريط بدون تداخل
        threat_type = None
        severity = "INFO"
        details = ""

        with status_placeholder.container():
            if phone_detected:
                threat_type = "ANTI_CAPTURE_VIOLATION"
                severity = "HIGH"
                details = "Mobile phone camera detected pointing at screen!"
                st.error(f"🚨 **{threat_type}:** {details}")
            elif person_count > 1:
                threat_type = "SHOULDER_SURFING"
                severity = "CRITICAL"
                details = (
                    f"Unauthorized viewer detected! ({person_count} persons in"
                    " frame)"
                )
                st.error(f"🚨 **{threat_type}:** {details}")
            elif person_count == 0:
                st.warning(
                    "⚠️ **USER AWAY:** Screen is currently unattended."
                )
            else:
                st.success(
                    "✅ **SECURE:** Authorized user only (1 person detected)."
                )

        # حفظ الدليل وتسجيل الحدث عند وجود تهديد
        now = datetime.now().timestamp()
        if threat_type and (now - last_alert_time > cooldown_sec):
            ts_file = datetime.now().strftime("%Y%m%d_%H%M%S")
            img_path = f"Evidence/{threat_type}_{ts_file}.jpg"
            cv2.imwrite(img_path, frame)
            log_security_event(threat_type, severity, details, img_path)
            display_logs()
            last_alert_time = now

        # عرض الفريم في الواجهة
        display_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_placeholder.image(
            display_frame, channels="RGB", use_container_width=True
        )

    cap.release()

# قسم معرض صور الأدلة أسفل الصفحة
st.markdown("---")
st.subheader("📸 Captured Forensic Evidence")
evidence_files = sorted(glob.glob("Evidence/*.jpg"), reverse=True)
if evidence_files:
    img_cols = st.columns(4)
    for idx, img_file in enumerate(evidence_files[:8]):
        with img_cols[idx % 4]:
            st.image(
                img_file,
                caption=os.path.basename(img_file),
                use_container_width=True,
            )
else:
    st.info(
        "No evidence images captured yet. Trigger an alert (raise a phone or"
        " have someone stand behind you) to test."
    )
