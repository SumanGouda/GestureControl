import cv2
import time
from src.detection.hand_detector import HandDetector
from src.controls.system_control import SystemControl


def start_capture(camera_index=0):
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        print("Cannot open camera due to an error")
        exit()

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    cv2.namedWindow('Webcam Feed', cv2.WINDOW_NORMAL)
    cv2.resizeWindow('Webcam Feed', 640, 480)

    detector = HandDetector(max_hands=1)
    controller = SystemControl()
    prev_time = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Can't receive frame (stream end?). Exiting ...")
            break

        frame = cv2.flip(frame, 1)  # mirror effect
        frame = frame[0:720, 300:1000]  # crop left and right edges

        frame, results = detector.find_hands(frame)
        landmark_list = detector.get_landmark_position(frame, results)

        if landmark_list:
            label_data = results.multi_handedness[0].classification[0]
            label = label_data.label
            confidence = label_data.score

            pinch_distance = detector.find_distance(landmark_list, 4, 8)
            palm_size = detector.find_distance(landmark_list, 0, 9)
            normalized_pinch = pinch_distance / palm_size

            # map normalized pinch ratio to a 0-100 control range
            level = max(0, min(100, (normalized_pinch - 0.2) / (1.2 - 0.2) * 100))

            # highlight thumb tip and index tip for visual confirmation
            x1, y1 = landmark_list[4][1:]
            x2, y2 = landmark_list[8][1:]
            cv2.circle(frame, (x1, y1), 10, (255, 0, 0), cv2.FILLED)
            cv2.circle(frame, (x2, y2), 10, (0, 0, 255), cv2.FILLED)
            cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            print(f"Label: {label}, Confidence: {confidence:.2f}, Normalized: {normalized_pinch:.2f}, Level: {int(level)}")

            # only act if MediaPipe is confident about the handedness label
            if confidence > 0.8:
                if label == "Right":
                    controller.set_volume(level)
                elif label == "Left":
                    controller.set_brightness(level)

        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if prev_time else 0
        prev_time = curr_time
        cv2.putText(frame, f'FPS: {int(fps)}', (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow('Webcam Feed', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    start_capture()