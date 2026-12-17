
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

# Open webcam
cap = cv2.VideoCapture(0)


def count_fingers(hand_landmarks, hand_label, frame_width):

    landmarks = hand_landmarks.landmark

    # Finger tip and lower joint positions
    finger_tips = [8, 12, 16, 20]
    finger_pips = [6, 10, 14, 18]

    count = 0

    # Check four fingers
    for tip, pip in zip(finger_tips, finger_pips):

        if landmarks[tip].y < landmarks[pip].y:
            count += 1

    # Check thumb
    thumb_tip = landmarks[4].x
    thumb_joint = landmarks[3].x

    if hand_label == "Right":
        if thumb_tip < thumb_joint:
            count += 1

    else:
        if thumb_tip > thumb_joint:
            count += 1

    return count


while cap.isOpened():

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(
        frame, cv2.COLOR_BGR2RGB
    )

    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:

        for i, hand_landmarks in enumerate(
            results.multi_hand_landmarks
        ):

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            hand_label = results.multi_handedness[
                i
            ].classification[0].label

            fingers = count_fingers(
                hand_landmarks,
                hand_label,
                frame.shape[1]
            )

            cv2.putText(
                frame,
                "Fingers: " + str(fingers),
                (30, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (0, 255, 0),
                3
            )

    else:

        cv2.putText(
            frame,
            "Show Your Hand",
            (30, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    cv2.imshow("AI Finger Counting", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
hands.close()
cv2.destroyAllWindows()
