import cv2
import mediapipe as mp


class HandDetector:
    def __init__(self, max_hands=2, detection_confidence=0.7, tracking_confidence=0.7):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )
        self.mp_draw = mp.solutions.drawing_utils

    def find_hands(self, frame, draw=True):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)

        if results.multi_hand_landmarks and draw:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(
                    frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS
                )

        return frame, results
    
    def get_landmark_position(self, frame, results, hand_index=0):
        landmark_list = []

        if results.multi_hand_landmarks:
            hand = results.multi_hand_landmarks[hand_index]
            h, w, c = frame.shape

            for id, lm in enumerate(hand.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                # lm.z indicates how far the landmark is from the wrist (depth)
                landmark_list.append([id, cx, cy])

        return landmark_list
    
    def find_distance(self, landmark_list, id1, id2):
        x1, y1 = landmark_list[id1][1:]
        x2, y2 = landmark_list[id2][1:]
        distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        return distance
    
    def get_hand_label(self, results, hand_index=0):
        if results.multi_handedness:
            label = results.multi_handedness[hand_index].classification[0].label
            return label
        return None