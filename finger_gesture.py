import cv2
import mediapipe as mp
import pyautogui
import time

# === Inisialisasi MediaPipe ===
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.8,
    min_tracking_confidence=0.8
)

# === Variabel kontrol ===
last_time = 0
cooldown = 0.6  # jeda minimal antar gesture (detik)
action = "DIAM"  # default
previous_count = -1
stable_frames = 0
required_stable = 3

# === Fungsi untuk menghitung jumlah jari terbuka ===
def count_fingers(hand_landmarks):
    landmarks = hand_landmarks.landmark
    finger_tips = [8, 12, 16, 20]  # index, middle, ring, pinky
    thumb_tip = 4
    count = 0

    # Deteksi 4 jari (vertikal)
    for tip in finger_tips:
        if landmarks[tip].y < landmarks[tip - 2].y - 0.05:  # toleransi ketat
            count += 1

    # Deteksi ibu jari (horizontal)
    if landmarks[thumb_tip].x < landmarks[thumb_tip - 2].x - 0.04:
        count += 1

    return count

# === Buka kamera ===
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    finger_count = 0  # default

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            finger_count = count_fingers(hand_landmarks)

    # === Filter stabilitas ===
    if finger_count == previous_count:
        stable_frames += 1
    else:
        stable_frames = 0
    previous_count = finger_count

    now = time.time()

    if stable_frames >= required_stable and (now - last_time > cooldown):
        if finger_count == 0:
            action = "DIAM"
        elif finger_count == 1:
            action = "LOMPAT"
            pyautogui.press("up")
        elif finger_count == 2:
            action = "TURUN"
            pyautogui.press("down")
        elif finger_count == 3:
            action = "KANAN"
            pyautogui.press("right")
        elif finger_count == 4:
            action = "KIRI"
            pyautogui.press("left")
        else:
            action = "DIAM"

        print(f"Aksi: {action} | Jari: {finger_count}")
        last_time = now

    # === Tampilan teks di layar ===
    # Outline putih
    cv2.putText(frame, f"Jari: {finger_count}", (30, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 6)
    cv2.putText(frame, f"Aksi: {action}", (30, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 6)

    # Isi teks hitam
    cv2.putText(frame, f"Jari: {finger_count}", (30, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 0, 0), 2)
    cv2.putText(frame, f"Aksi: {action}", (30, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 0, 0), 2)

    # Info bawah
    cv2.putText(frame, "Tekan ESC untuk keluar", (30, frame.shape[0] - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (50, 50, 50), 2)

    cv2.imshow("Gesture Control", frame)

    # ESC untuk keluar
    if cv2.waitKey(5) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
print("Program selesai.")
#Gesture Sensor Game – Subway Surfers Controller
#Created by Rikz @2025