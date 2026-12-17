
import cv2
import mediapipe as mp

# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Function to count fingers
def count_fingers(hand_landmarks, hand_label):

    fingers = []

    # Index, Middle, Ring and Little fingers
    finger_tips = [8, 12, 16, 20]
    finger_pips = [6, 10, 14, 18]

    for tip, pip in zip(finger_tips, finger_pips):

        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[pip].y:
            fingers.append(1)
        else:
            fingers.append(0)

    # Thumb detection
    thumb_tip = hand_landmarks.landmark[4]
    thumb_joint = hand_landmarks.landmark[3]

    if hand_label == "Right":
        if thumb_tip.x < thumb_joint.x:
            fingers.append(1)
        else:
            fingers.append(0)
    else:
        if thumb_tip.x > thumb_joint.x:
            fingers.append(1)
        else:
            fingers.append(0)

    return sum(fingers)


# Function to recognize gestures
def recognize_gesture(count):

    gestures = {
        0: "CLOSED FIST",
        1: "ONE FINGER",
        2: "TWO FINGERS",
        3: "THREE FINGERS",
        4: "FOUR FINGERS",
        5: "OPEN PALM"
    }

    return gestures.get(count, "UNKNOWN")


# Start webcam
cap = cv2.VideoCapture(0)

print("Touchless Calculator - Gesture Recognition Started")
print("Press Q to exit")

while cap.isOpened():

    success, frame = cap.read()

    if not success:
        print("Unable to access webcam")
        break

    # Flip camera
    frame = cv2.flip(frame, 1)

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect hand
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:

        for hand_landmarks, handedness in zip(
            results.multi_hand_landmarks,
            results.multi_handedness
        ):

            hand_label = handedness.classification[0].label

            # Draw hand landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Count fingers
            finger_count = count_fingers(
                hand_landmarks,
                hand_label
            )

            # Recognize gesture
            gesture = recognize_gesture(finger_count)

            # Display gesture
            cv2.putText(
                frame,
                gesture,
                (30, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Fingers: {finger_count}",
                (30, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

    else:
        cv2.putText(
            frame,
            "No Hand Detected",
            (30, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    # Show output
    cv2.imshow(
        "Touchless Calculator - Gesture Recognition",
        frame
    )

    # Exit using Q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
hands.close()
cv2.destroyAllWindows()

print("Gesture Recognition Stopped")
