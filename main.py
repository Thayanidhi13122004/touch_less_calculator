
import cv2
import mediapipe as mp
import numpy as np
import time

from calculator import Calculator

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

calc = Calculator()

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

button_width = 100
button_height = 80
start_x = 30
start_y = 180

last_selected = None
selection_start = 0
cooldown = 0.8

cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (500, 600))

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    selected_button = None

    # Detect index finger
    if results.multi_hand_landmarks:

        hand_landmarks = results.multi_hand_landmarks[0]

        mp_draw.draw_landmarks(
            frame,
            hand_landmarks,
            mp_hands.HAND_CONNECTIONS
        )

        index_tip = hand_landmarks.landmark[8]

        finger_x = int(index_tip.x * 500)
        finger_y = int(index_tip.y * 600)

        cv2.circle(
            frame,
            (finger_x, finger_y),
            12,
            (0, 255, 255),
            -1
        )

        # Check which button is under the finger
        for row_index, row in enumerate(buttons):

            for col_index, button in enumerate(row):

                x = start_x + col_index * button_width
                y = start_y + row_index * button_height

                if (x <= finger_x <= x + 90 and
                    y <= finger_y <= y + 65):

                    selected_button = button

    # Draw calculator
    cv2.putText(
        frame, "TOUCHLESS CALCULATOR",
        (35, 40), cv2.FONT_HERSHEY_SIMPLEX,
        0.8, (255, 255, 255), 2
    )

    cv2.rectangle(frame, (30, 70), (470, 145),
                  (255, 255, 255), -1)

    cv2.putText(
        frame, calc.expression,
        (45, 115), cv2.FONT_HERSHEY_SIMPLEX,
        0.8, (0, 0, 0), 2
    )

    # Draw buttons
    for row_index, row in enumerate(buttons):

        for col_index, button in enumerate(row):

            x = start_x + col_index * button_width
            y = start_y + row_index * button_height

            color = (0, 255, 0)

            if button == selected_button:
                color = (0, 255, 255)

            cv2.rectangle(
                frame, (x, y), (x + 90, y + 65),
                color, 2
            )

            cv2.putText(
                frame, button,
                (x + 30, y + 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, color, 2
            )

    # Select button after holding finger still
    current_time = time.time()

    if selected_button is None:
        last_selected = None

    elif selected_button != last_selected:
        last_selected = selected_button
        selection_start = current_time

    elif current_time - selection_start >= cooldown:

        if selected_button == "C":
            calc.clear()

        elif selected_button == "=":
            calc.calculate()

        else:
            calc.add_value(selected_button)

        last_selected = None
        selection_start = current_time

    cv2.imshow("Touchless Calculator", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()
