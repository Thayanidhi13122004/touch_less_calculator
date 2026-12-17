
import cv2

# Calculator window settings
width = 500
height = 600

# Create calculator screen
window = "Touchless Virtual Calculator"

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

def draw_calculator(frame, expression, result):

    # Title
    cv2.putText(frame, "TOUCHLESS CALCULATOR",
                (45, 40), cv2.FONT_HERSHEY_SIMPLEX,
                0.9, (255, 255, 255), 2)

    # Display expression
    cv2.rectangle(frame, (30, 70), (470, 145),
                  (255, 255, 255), -1)

    cv2.putText(frame, expression,
                (45, 115), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (0, 0, 0), 2)

    # Display result
    cv2.putText(frame, "Result: " + str(result),
                (30, 165), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 0), 2)

    # Draw calculator buttons
    for row_index, row in enumerate(buttons):

        for col_index, button in enumerate(row):

            x = start_x + col_index * button_width
            y = start_y + row_index * button_height

            cv2.rectangle(frame,
                          (x, y),
                          (x + 90, y + 65),
                          (255, 255, 255), 2)

            cv2.putText(frame, button,
                        (x + 30, y + 45),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)

    return frame


# Run calculator interface
if __name__ == "__main__":

    expression = "10+5"
    result = "15"

    frame = 255 * __import__("numpy").ones(
        (height, width, 3), dtype="uint8"
    )

    frame = draw_calculator(frame, expression, result)

    cv2.imshow(window, frame)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
