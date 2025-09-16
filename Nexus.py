import cv2
import mediapipe as mp
import pyautogui
import time
import math
import speech_recognition as sr
import threading

# --- INITIAL SETUP ---
cam = cv2.VideoCapture(0)
face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)
screen_w, screen_h = pyautogui.size()

# --- STATE & CONFIGURATION VARIABLES ---
is_mouse_active = False
smooth_x, smooth_y = screen_w / 2, screen_h / 2
SMOOTHING_FACTOR = 0.8
frame_counter = 0
FRAME_SKIP_RATE = 3

# Visual feedback variables
feedback_click = 0
feedback_right_click = 0
feedback_scroll_up = 0
feedback_scroll_down = 0


# --- VOICE COMMAND FUNCTION (runs in a separate thread) ---
def listen_for_commands():
    global is_mouse_active, feedback_scroll_up, feedback_scroll_down, feedback_click, feedback_right_click
    r = sr.Recognizer()
    r.energy_threshold = 3000  # Manually set sensitivity
    r.dynamic_energy_threshold = False

    with sr.Microphone(device_index=0) as source:
        print("Calibrating for ambient noise...")
        r.adjust_for_ambient_noise(source, duration=1.5)
        print("Listening for 'Hi Nexus' to toggle system, or 'Nexus [command]' for actions...")

        while True:
            try:
                audio = r.listen(source)
                text = r.recognize_google(audio).lower()
                print(f"Heard: '{text}'")

                # (UPDATED) Wake word changed to "hi nexus"
                if "hi nexus" in text:
                    is_mouse_active = not is_mouse_active
                    print(f"System Toggled: {is_mouse_active}")

                elif "nexus" in text:
                    if is_mouse_active:
                        # Voice commands for scrolling
                        if "scroll up" in text:
                            pyautogui.scroll(200)
                            feedback_scroll_up = 10
                        elif "scroll down" in text:
                            pyautogui.scroll(-200)
                            feedback_scroll_down = 10
                        # Voice commands for clicking
                        elif "left click" in text or "select" in text:
                            pyautogui.click()
                            feedback_click = 10
                        elif "right click" in text:
                            pyautogui.rightClick()
                            feedback_right_click = 10
                        # Voice commands for cursor nudging
                        elif "move left" in text:
                            pyautogui.move(-150, 0)
                        elif "move right" in text:
                            pyautogui.move(150, 0)
                        elif "move up" in text:
                            pyautogui.move(0, -150)
                        elif "move down" in text:
                            pyautogui.move(0, 150)



            except sr.UnknownValueError:
                pass
            except sr.RequestError as e:
                print(f"Could not request results; {e}")


# Start the voice listener in a background thread
voice_thread = threading.Thread(target=listen_for_commands)
voice_thread.daemon = True
voice_thread.start()

while True:
    _, frame = cam.read()
    frame = cv2.flip(frame, 1)
    frame_h, frame_w, _ = frame.shape
    frame_counter += 1

    if is_mouse_active:
        cv2.putText(frame, "Nexus: ON", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Nexus: OFF", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Visual feedback system
    if feedback_click > 0:
        feedback_x = int(smooth_x * frame_w / screen_w)
        feedback_y = int(smooth_y * frame_h / screen_h)
        cv2.circle(frame, (feedback_x, feedback_y), 30, (0, 255, 255), 3)  # Yellow for left click
        feedback_click -= 1
    if feedback_right_click > 0:
        feedback_x = int(smooth_x * frame_w / screen_w)
        feedback_y = int(smooth_y * frame_h / screen_h)
        cv2.circle(frame, (feedback_x, feedback_y), 30, (255, 0, 0), 3)  # Blue for right click
        feedback_right_click -= 1
    if feedback_scroll_up > 0:
        cv2.arrowedLine(frame, (frame_w - 50, 150), (frame_w - 50, 50), (0, 255, 0), 4)
        feedback_scroll_up -= 1
    if feedback_scroll_down > 0:
        cv2.arrowedLine(frame, (frame_w - 50, 50), (frame_w - 50, 150), (0, 255, 0), 4)
        feedback_scroll_down -= 1

    if frame_counter % FRAME_SKIP_RATE == 0:
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        output = face_mesh.process(rgb_frame)
        landmark_points = output.multi_face_landmarks

        if landmark_points and is_mouse_active:
            landmarks = landmark_points[0].landmark

            # Cursor Movement with Head
            iris_center = landmarks[473]
            target_x = screen_w * iris_center.x
            target_y = screen_h * iris_center.y
            smooth_x = SMOOTHING_FACTOR * smooth_x + (1 - SMOOTHING_FACTOR) * target_x
            smooth_y = SMOOTHING_FACTOR * smooth_y + (1 - SMOOTHING_FACTOR) * target_y
            pyautogui.moveTo(smooth_x, smooth_y)

    cv2.imshow('Nexus: AI Eye Assistant', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

