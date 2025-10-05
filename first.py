# import cv2
# import mediapipe as mp
# import numpy as np
# import pyautogui
# import time

# # Initialize MediaPipe Hands
# mp_hands = mp.solutions.hands
# mp_drawing = mp.solutions.drawing_utils

# # Start webcam capture
# cap = cv2.VideoCapture(0)

# # Variables for gesture tracking
# initial_x = None
# gesture_active = False
# swipe_threshold = 0.15  # Lowered for easier detection
# cooldown_time = 1.0  # 1 second cooldown
# last_swipe_time = 0

# with mp_hands.Hands(
#     model_complexity=0,
#     min_detection_confidence=0.5,
#     min_tracking_confidence=0.5
# ) as hands:
#     while cap.isOpened():
#         success, image = cap.read()
#         if not success:
#             print("Ignoring empty camera frame.")
#             continue

#         # Flip the image horizontally for a selfie-view display
#         image = cv2.flip(image, 1)

#         # Convert to RGB for MediaPipe processing
#         image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#         image_rgb.flags.writeable = False

#         # Process the image and find hands
#         results = hands.process(image_rgb)

#         # Draw hand landmarks if detected
#         image_rgb.flags.writeable = True
#         image = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)

#         current_time = time.time()

#         if results.multi_hand_landmarks:
#             for hand_landmarks in results.multi_hand_landmarks:
#                 mp_drawing.draw_landmarks(
#                     image,
#                     hand_landmarks,
#                     mp_hands.HAND_CONNECTIONS
#                 )

#                 # Get wrist position
#                 wrist = hand_landmarks.landmark[0]
#                 current_x = wrist.x

#                 # Start gesture if not active and cooldown is over
#                 if not gesture_active and (current_time - last_swipe_time > cooldown_time):
#                     gesture_active = True
#                     initial_x = current_x
#                     print("Gesture started at x:", initial_x)

#                 # Check for swipe completion
#                 if gesture_active and initial_x is not None:
#                     delta_x = current_x - initial_x
#                     if abs(delta_x) > swipe_threshold:
#                         if current_time - last_swipe_time > cooldown_time:
#                             print("Attempting window switch...")
#                             if delta_x > 0:
#                                 print("Swipe Right detected!")
#                                 pyautogui.hotkey('alt', 'tab')
#                             else:
#                                 print("Swipe Left detected!")
#                                 pyautogui.hotkey('alt', 'shift', 'tab')
#                             last_swipe_time = current_time
#                         gesture_active = False
#                         initial_x = None
#                     elif abs(delta_x) < 0.05 and current_time - last_swipe_time > 0.5:  # Reset if minimal movement
#                         gesture_active = False
#                         initial_x = None

#         else:
#             # No hand detected: Reset after a short delay
#             if gesture_active and (current_time - last_swipe_time > 0.5):
#                 gesture_active = False
#                 initial_x = None

#         # Show the image
#         cv2.imshow('Hand Tracking', image)

#         # Exit on ESC or 'q' key
#         key = cv2.waitKey(5) & 0xFF
#         if key == 27 or key == ord('q'):
#             break

# cap.release()
# cv2.destroyAllWindows()




# import cv2
# import mediapipe as mp
# import numpy as np
# import pyautogui

# # Initialize MediaPipe Hands
# mp_hands = mp.solutions.hands
# mp_drawing = mp.solutions.drawing_utils

# # Start webcam capture
# cap = cv2.VideoCapture(0)

# # Variables to track movement
# prev_x = None
# swipe_threshold = 0.2  # Minimum x movement to detect a swipe

# with mp_hands.Hands(
#     model_complexity=0,
#     min_detection_confidence=0.5,
#     min_tracking_confidence=0.5
# ) as hands:
#     while cap.isOpened():
#         success, image = cap.read()
#         if not success:
#             print("Ignoring empty camera frame.")
#             continue

#         # Flip the image horizontally for a selfie-view display
#         image = cv2.flip(image, 1)

#         # Convert to RGB for MediaPipe processing
#         image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#         image_rgb.flags.writeable = False

#         # Process the image and find hands
#         results = hands.process(image_rgb)

#         # Draw hand landmarks if detected
#         image_rgb.flags.writeable = True
#         image = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
#         if results.multi_hand_landmarks:
#             for hand_landmarks in results.multi_hand_landmarks:
#                 mp_drawing.draw_landmarks(
#                     image,
#                     hand_landmarks,
#                     mp_hands.HAND_CONNECTIONS
#                 )

#                 # Get wrist position
#                 wrist = hand_landmarks.landmark[0]
#                 current_x = wrist.x

#                 # Detect swipe direction and trigger window switch
#                 if prev_x is not None:
#                     delta_x = current_x - prev_x
#                     if delta_x > swipe_threshold:
#                         print("Swipe Right detected!")
#                         pyautogui.hotkey('alt', 'tab')  # Switch to next window
#                     elif delta_x < -swipe_threshold:
#                         print("Swipe Left detected!")
#                         pyautogui.hotkey('alt', 'shift', 'tab')  # Switch to previous window

#                 prev_x = current_x  # Update previous position

#         # Show the image
#         cv2.imshow('Hand Tracking', image)

#         # Exit on ESC or 'q' key
#         key = cv2.waitKey(5) & 0xFF
#         if key == 27 or key == ord('q'):  # 27 is ESC, 113 is 'q'
#             break

# cap.release()
# cv2.destroyAllWindows()


"""below is the main code for swipe gesture"""


# import cv2
# import mediapipe as mp
# import numpy as np
# import pyautogui
# import time


# class HandGestureController:
#     def __init__(self, swipe_threshold=0.2, debounce_time=1.0):
#         self.mp_hands = mp.solutions.hands
#         self.mp_drawing = mp.solutions.drawing_utils
#         self.cap = cv2.VideoCapture(0)

#         # Swipe control variables
#         self.prev_x = None
#         self.swipe_threshold = swipe_threshold
#         self.last_action_time = 0
#         self.debounce_time = debounce_time  # Time gap between actions (seconds)

#     def process_frame(self, image):
#         """Flip, convert and process image with MediaPipe Hands."""
#         image = cv2.flip(image, 1)  # Mirror effect
#         image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#         image_rgb.flags.writeable = False
#         return image, image_rgb

#     def detect_gestures(self, hand_landmarks):
#         """Detect swipe gestures from wrist movement."""
#         wrist = hand_landmarks.landmark[0]  # Wrist landmark
#         current_x = wrist.x

#         if self.prev_x is not None:
#             delta_x = current_x - self.prev_x
#             current_time = time.time()

#             if current_time - self.last_action_time > self.debounce_time:
#                 if delta_x > self.swipe_threshold:
#                     print("👉 Swipe Right detected")
#                     pyautogui.hotkey('alt', 'tab')
#                     self.last_action_time = current_time
#                 elif delta_x < -self.swipe_threshold:
#                     print("👈 Swipe Left detected")
#                     pyautogui.hotkey('alt', 'shift', 'tab')
#                     self.last_action_time = current_time

#         self.prev_x = current_x

#     def run(self):
#         """Main loop for webcam hand tracking."""
#         with self.mp_hands.Hands(
#             model_complexity=0,
#             min_detection_confidence=0.5,
#             min_tracking_confidence=0.5
#         ) as hands:

#             while self.cap.isOpened():
#                 success, image = self.cap.read()
#                 if not success:
#                     print("Ignoring empty camera frame.")
#                     continue

#                 # Process frame
#                 image, image_rgb = self.process_frame(image)
#                 results = hands.process(image_rgb)

#                 # Draw landmarks & detect gestures
#                 if results.multi_hand_landmarks:
#                     for hand_landmarks in results.multi_hand_landmarks:
#                         self.mp_drawing.draw_landmarks(
#                             image,
#                             hand_landmarks,
#                             self.mp_hands.HAND_CONNECTIONS
#                         )
#                         self.detect_gestures(hand_landmarks)

#                 # Display output
#                 cv2.imshow('Hand Tracking - Swipe Gestures', image)

#                 # Exit on ESC or Q
#                 key = cv2.waitKey(5) & 0xFF
#                 if key in [27, ord('q')]:
#                     break

#         self.cap.release()
#         cv2.destroyAllWindows()


# if __name__ == "__main__":
#     controller = HandGestureController(swipe_threshold=0.2, debounce_time=1.0)
#     controller.run()




#demo code for volume

# import cv2
# import mediapipe as mp


# class HandTracker():
#     def __init__(self, mode=False, maxHands=2, detectionCon=0.5, modelComplexity=1, trackCon=0.5):
#         self.mode = mode
#         self.maxHands = maxHands
#         self.detectionCon = detectionCon
#         self.modelComplex = modelComplexity
#         self.trackCon = trackCon
#         self.mpHands = mp.solutions.hands
#         self.hands = self.mpHands.Hands(self.mode, self.maxHands, self.modelComplex,
#                                         self.detectionCon, self.trackCon)
#         self.mpDraw = mp.solutions.drawing_utils

#     def handsFinder(self, image, draw=True):
#         imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#         self.results = self.hands.process(imageRGB)

#         if self.results.multi_hand_landmarks:
#             for handLms in self.results.multi_hand_landmarks:

#                 if draw:
#                     self.mpDraw.draw_landmarks(image, handLms, self.mpHands.HAND_CONNECTIONS)
#         return image

#     def positionFinder(self, image, handNo=0, draw=True):
#         lmlist = []
#         if self.results.multi_hand_landmarks:
#             Hand = self.results.multi_hand_landmarks[handNo]
#             for id, lm in enumerate(Hand.landmark):
#                 h, w, c = image.shape
#                 cx, cy = int(lm.x * w), int(lm.y * h)
#                 lmlist.append([id, cx, cy])
#             if draw:
#                 cv2.circle(image, (cx, cy), 15, (255, 0, 255), cv2.FILLED)

#         return lmlist

# def main():
#     cap = cv2.VideoCapture(0)
#     tracker = HandTracker()

#     while True:
#         success, image = cap.read()
#         image = tracker.handsFinder(image)
#         lmList = tracker.positionFinder(image,draw=False)
#         if len(lmList) != 0:
#             print(lmList[4])

#         cv2.imshow("Video", image)
#         cv2.waitKey(1)

# if __name__ == "__main__":
#     main()



"""
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""



# import cv2
# import time
# import math
# import numpy as np
# from comtypes import CLSCTX_ALL
# from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
# import HTM

# # Set up audio utilities and get the volume range
# devices = AudioUtilities.GetSpeakers()
# interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
# volume = interface.QueryInterface(IAudioEndpointVolume)

# vol_range = volume.GetVolumeRange()
# minVol = vol_range[0]
# maxVol = vol_range[1]

# # Set up video capture
# cap = cv2.VideoCapture(0)
# cap.set(3, 640)
# cap.set(4, 480)

# # Initialize hand tracker
# detector = HTM.HandTracker(detectionCon=0.7)

# # Initialize time variables for FPS calculation
# pTime, cTime = 0, 0

# # Initialize volume variables
# vol, volBar, volPer = 0, 0, 0

# while True:
#     success, img = cap.read()
#     if not success:
#         break

#     img = detector.handsFinder(img)
#     lmList = detector.positionFinder(img, draw=False)

#     if lmList:
#         x1, y1 = lmList[4][1], lmList[4][2]
#         x2, y2 = lmList[8][1], lmList[8][2]
#         cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

#         # Draw landmarks and lines
#         cv2.circle(img, (x1, y1), 10, (0, 255, 0), cv2.FILLED)
#         cv2.circle(img, (x2, y2), 10, (0, 255, 0), cv2.FILLED)
#         cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
#         cv2.circle(img, (cx, cy), 10, (0, 255, 0), cv2.FILLED)

#         # Calculate the length between two points
#         length = math.hypot(x2 - x1, y2 - y1)

#         # Convert length to volume values
#         volBar = np.interp(length, [50, 150], [400, 150])
#         volPer = np.interp(length, [50, 150], [0, 100])
#         vol = np.interp(length, [50, 150], [minVol, maxVol])

#         # Set the volume
#         volume.SetMasterVolumeLevel(vol, None)

#         # Draw volume bar
#         cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)
#         cv2.rectangle(img, (50, int(volBar)), (85, 400), (0, 255, 0), cv2.FILLED)
#         cv2.putText(img, f'{int(volPer)} %', (40, 450), cv2.FONT_HERSHEY_PLAIN, 3, (0, 255, 0), 2)

#         # Change color if length is less than 50
#         if length < 50:
#             cv2.circle(img, (cx, cy), 10, (0, 255, 255), cv2.FILLED)

#     # Calculate and display FPS
#     cTime = time.time()
#     fps = int(1 // (cTime - pTime))
#     pTime = cTime
#     cv2.putText(img, f'FPS: {fps}', (40, 70), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 0), 2)

#     # Show the image
#     cv2.imshow('Image', img)

#     # Break the loop if 'q' is pressed
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# # Release the capture and close windows
# cap.release()
# cv2.destroyAllWindows()






'''combining both the codes together that is - Code A: swipe gestures for window switching + Code B: volume control with finger pinch'''

# import cv2
# import mediapipe as mp
# import numpy as np
# import pyautogui
# import time
# import math
# from comtypes import CLSCTX_ALL
# from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
# import HTM

# # ----------------- Audio Setup -----------------
# devices = AudioUtilities.GetSpeakers()
# interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
# volume = interface.QueryInterface(IAudioEndpointVolume)
# vol_range = volume.GetVolumeRange()
# minVol, maxVol = vol_range[0], vol_range[1]

# # ----------------- Hand Gesture Controller (Swipe) -----------------
# class HandGestureController:
#     def __init__(self, swipe_threshold=0.2, debounce_time=1.0):
#         self.mp_hands = mp.solutions.hands
#         self.mp_drawing = mp.solutions.drawing_utils
#         self.prev_x = None
#         self.swipe_threshold = swipe_threshold
#         self.last_action_time = 0
#         self.debounce_time = debounce_time  # Time gap between actions (seconds)

#     def detect_gestures(self, image, results):
#         if results.multi_hand_landmarks:
#             for hand_landmarks in results.multi_hand_landmarks:
#                 self.mp_drawing.draw_landmarks(
#                     image, hand_landmarks, self.mp_hands.HAND_CONNECTIONS
#                 )

#                 wrist = hand_landmarks.landmark[0]  # Wrist landmark
#                 current_x = wrist.x

#                 if self.prev_x is not None:
#                     delta_x = current_x - self.prev_x
#                     current_time = time.time()

#                     if current_time - self.last_action_time > self.debounce_time:
#                         if delta_x > self.swipe_threshold:
#                             print("👉 Swipe Right detected")
#                             pyautogui.hotkey('alt', 'tab')
#                             self.last_action_time = current_time
#                         elif delta_x < -self.swipe_threshold:
#                             print("👈 Swipe Left detected")
#                             pyautogui.hotkey('alt', 'shift', 'tab')
#                             self.last_action_time = current_time

#                 self.prev_x = current_x

# # ----------------- Volume Control (Pinch) -----------------
# class VolumeController:
#     def __init__(self):
#         self.detector = HTM.HandTracker(detectionCon=0.7)
#         self.vol, self.volBar, self.volPer = 0, 400, 0

#     def control_volume(self, img):
#         img = self.detector.handsFinder(img)
#         lmList = self.detector.positionFinder(img, draw=False)

#         if lmList:
#             x1, y1 = lmList[4][1], lmList[4][2]
#             x2, y2 = lmList[8][1], lmList[8][2]
#             cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

#             # Draw landmarks and lines
#             cv2.circle(img, (x1, y1), 10, (0, 255, 0), cv2.FILLED)
#             cv2.circle(img, (x2, y2), 10, (0, 255, 0), cv2.FILLED)
#             cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
#             cv2.circle(img, (cx, cy), 10, (0, 255, 0), cv2.FILLED)

#             # Calculate length
#             length = math.hypot(x2 - x1, y2 - y1)

#             # Convert to volume
#             self.volBar = np.interp(length, [50, 150], [400, 150])
#             self.volPer = np.interp(length, [50, 150], [0, 100])
#             self.vol = np.interp(length, [50, 150], [minVol, maxVol])

#             # Set system volume
#             volume.SetMasterVolumeLevel(self.vol, None)

#             # Draw volume bar
#             cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)
#             cv2.rectangle(img, (50, int(self.volBar)), (85, 400), (0, 255, 0), cv2.FILLED)
#             cv2.putText(img, f'{int(self.volPer)} %', (40, 450),
#                         cv2.FONT_HERSHEY_PLAIN, 3, (0, 255, 0), 2)

#             if length < 50:
#                 cv2.circle(img, (cx, cy), 10, (0, 255, 255), cv2.FILLED)

#         return img

# # ----------------- Main Loop -----------------
# def main():
#     cap = cv2.VideoCapture(0)
#     cap.set(3, 640)
#     cap.set(4, 480)

#     gesture_controller = HandGestureController()
#     volume_controller = VolumeController()

#     mp_hands = mp.solutions.hands
#     with mp_hands.Hands(
#         model_complexity=0,
#         min_detection_confidence=0.5,
#         min_tracking_confidence=0.5
#     ) as hands:

#         pTime = 0
#         while True:
#             success, img = cap.read()
#             if not success:
#                 break

#             # MediaPipe processing for swipe
#             image_rgb = cv2.cvtColor(cv2.flip(img, 1), cv2.COLOR_BGR2RGB)
#             image_rgb.flags.writeable = False
#             results = hands.process(image_rgb)

#             # Detect swipes
#             gesture_controller.detect_gestures(img, results)

#             # Detect pinch volume control
#             img = volume_controller.control_volume(img)

#             # FPS
#             cTime = time.time()
#             fps = int(1 // (cTime - pTime)) if cTime != pTime else 0
#             pTime = cTime
#             cv2.putText(img, f'FPS: {fps}', (40, 70),
#                         cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 0), 2)

#             cv2.imshow("Hand Control - Swipe + Volume", img)

#             if cv2.waitKey(1) & 0xFF == ord('q'):
#                 break

#     cap.release()
#     cv2.destroyAllWindows()

# if __name__ == "__main__":
#     main()



"""Below is the code for britghness control hand gesture"""



# Importing Libraries
# import cv2
# import mediapipe as mp
# from math import hypot
# import screen_brightness_control as sbc
# import numpy as np

# # Initializing the Model
# mpHands = mp.solutions.hands
# hands = mpHands.Hands(
#     static_image_mode=False,
#     model_complexity=1,
#     min_detection_confidence=0.75,
#     min_tracking_confidence=0.75,
#     max_num_hands=2)

# Draw = mp.solutions.drawing_utils

# # Start capturing video from webcam
# cap = cv2.VideoCapture(0)

# while True:
#     # Read video frame by frame
#     _, frame = cap.read()

#     # Flip image
#     frame = cv2.flip(frame, 1)

#     # Convert BGR image to RGB image
#     frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#     # Process the RGB image
#     Process = hands.process(frameRGB)

#     landmarkList = []
#     # if hands are present in image(frame)
#     if Process.multi_hand_landmarks:
#         # detect handmarks
#         for handlm in Process.multi_hand_landmarks:
#             for _id, landmarks in enumerate(handlm.landmark):
#                 # store height and width of image
#                 height, width, color_channels = frame.shape

#                 # calculate and append x, y coordinates
#                 # of handmarks from image(frame) to lmList
#                 x, y = int(landmarks.x*width), int(landmarks.y*height)
#                 landmarkList.append([_id, x, y])

#             # draw Landmarks
#             Draw.draw_landmarks(frame, handlm,
#                                 mpHands.HAND_CONNECTIONS)

#     # If landmarks list is not empty
#     if landmarkList != []:
#         # store x,y coordinates of (tip of) thumb
#         x_1, y_1 = landmarkList[4][1], landmarkList[4][2]

#         # store x,y coordinates of (tip of) index finger
#         x_2, y_2 = landmarkList[8][1], landmarkList[8][2]

#         # draw circle on thumb and index finger tip
#         cv2.circle(frame, (x_1, y_1), 7, (0, 255, 0), cv2.FILLED)
#         cv2.circle(frame, (x_2, y_2), 7, (0, 255, 0), cv2.FILLED)

#         # draw line from tip of thumb to tip of index finger
#         cv2.line(frame, (x_1, y_1), (x_2, y_2), (0, 255, 0), 3)

#         # calculate square root of the sum of
#         # squares of the specified arguments.
#         L = hypot(x_2-x_1, y_2-y_1)

#         # 1-D linear interpolant to a function
#         # with given discrete data points
#         # (Hand range 15 - 220, Brightness
#         # range 0 - 100), evaluated at length.
#         b_level = np.interp(L, [15, 220], [0, 100])

#         # set brightness
#         sbc.set_brightness(int(b_level))

#     # Display Video and when 'q' is entered, destroy 
#     # the window
#     cv2.imshow('Image', frame)
#     if cv2.waitKey(1) & 0xff == ord('q'):
#         break

"""Below is the code for brightness control but only from right hand"""

# Importing Libraries
# import cv2
# import mediapipe as mp
# from math import hypot
# import screen_brightness_control as sbc
# import numpy as np

# # Initializing the Model
# mpHands = mp.solutions.hands
# hands = mpHands.Hands(
#     static_image_mode=False,
#     model_complexity=1,
#     min_detection_confidence=0.75,
#     min_tracking_confidence=0.75,
#     max_num_hands=2)

# Draw = mp.solutions.drawing_utils

# # Start capturing video from webcam
# cap = cv2.VideoCapture(0)

# while True:
#     # Read video frame by frame
#     _, frame = cap.read()

#     # Flip image
#     frame = cv2.flip(frame, 1)

#     # Convert BGR image to RGB image
#     frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#     # Process the RGB image
#     Process = hands.process(frameRGB)

#     landmarkList = []
#     # if hands are present in image(frame)
#     if Process.multi_hand_landmarks:
#         for idx, handlm in enumerate(Process.multi_hand_landmarks):
#             # ✅ Check handedness (Right / Left)
#             handedness = Process.multi_handedness[idx].classification[0].label

#             if handedness == "Right":   # Only use right hand
#                 for _id, landmarks in enumerate(handlm.landmark):
#                     height, width, color_channels = frame.shape
#                     x, y = int(landmarks.x*width), int(landmarks.y*height)
#                     landmarkList.append([_id, x, y])

#                 # draw Landmarks
#                 Draw.draw_landmarks(frame, handlm,
#                                     mpHands.HAND_CONNECTIONS)

#     # If landmarks list is not empty
#     if landmarkList != []:
#         x_1, y_1 = landmarkList[4][1], landmarkList[4][2]   # thumb tip
#         x_2, y_2 = landmarkList[8][1], landmarkList[8][2]   # index tip

#         cv2.circle(frame, (x_1, y_1), 7, (0, 255, 0), cv2.FILLED)
#         cv2.circle(frame, (x_2, y_2), 7, (0, 255, 0), cv2.FILLED)
#         cv2.line(frame, (x_1, y_1), (x_2, y_2), (0, 255, 0), 3)

#         # Distance between thumb & index
#         L = hypot(x_2-x_1, y_2-y_1)

#         # Map distance to brightness
#         b_level = np.interp(L, [15, 220], [0, 100])
#         sbc.set_brightness(int(b_level))

#     cv2.imshow('Image', frame)
#     if cv2.waitKey(1) & 0xff == ord('q'):
#         break



'''combining all the codes together that is - Code A: swipe gestures for window switching + Code B: volume control with finger pinch + code c: brightness conrol system'''


# import cv2
# import mediapipe as mp
# import numpy as np
# import pyautogui
# import time
# import math
# from comtypes import CLSCTX_ALL
# from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
# import screen_brightness_control as sbc
# import HTM

# # ----------------- Audio Setup -----------------
# devices = AudioUtilities.GetSpeakers()
# interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
# volume = interface.QueryInterface(IAudioEndpointVolume)
# vol_range = volume.GetVolumeRange()
# minVol, maxVol = vol_range[0], vol_range[1]

# # ----------------- Hand Gesture Controller (Swipe) -----------------
# class HandGestureController:
#     def __init__(self, swipe_threshold=0.2, debounce_time=1.0):
#         self.mp_hands = mp.solutions.hands
#         self.mp_drawing = mp.solutions.drawing_utils
#         self.prev_x = None
#         self.swipe_threshold = swipe_threshold
#         self.last_action_time = 0
#         self.debounce_time = debounce_time  # Time gap between actions (seconds)

#     def detect_gestures(self, image, results):
#         if results.multi_hand_landmarks:
#             for hand_landmarks in results.multi_hand_landmarks:
#                 self.mp_drawing.draw_landmarks(
#                     image, hand_landmarks, self.mp_hands.HAND_CONNECTIONS
#                 )

#                 wrist = hand_landmarks.landmark[0]  # Wrist landmark
#                 current_x = wrist.x

#                 if self.prev_x is not None:
#                     delta_x = current_x - self.prev_x
#                     current_time = time.time()

#                     if current_time - self.last_action_time > self.debounce_time:
#                         if delta_x > self.swipe_threshold:
#                             print("👉 Swipe Right detected")
#                             pyautogui.hotkey('alt', 'tab')
#                             self.last_action_time = current_time
#                         elif delta_x < -self.swipe_threshold:
#                             print("👈 Swipe Left detected")
#                             pyautogui.hotkey('alt', 'shift', 'tab')
#                             self.last_action_time = current_time

#                 self.prev_x = current_x

# # ----------------- Volume Control (Left Hand Pinch) -----------------
# class VolumeController:
#     def __init__(self):
#         self.vol, self.volBar, self.volPer = 0, 400, 0

#     def control_volume(self, img, lmList, hand_label):
#         if lmList and hand_label == "Left":  # Only LEFT hand for volume
#             x1, y1 = lmList[4][1], lmList[4][2]
#             x2, y2 = lmList[8][1], lmList[8][2]
#             cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

#             # Draw landmarks and line
#             cv2.circle(img, (x1, y1), 10, (0, 255, 0), cv2.FILLED)
#             cv2.circle(img, (x2, y2), 10, (0, 255, 0), cv2.FILLED)
#             cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
#             cv2.circle(img, (cx, cy), 10, (0, 255, 0), cv2.FILLED)

#             # Calculate pinch distance
#             length = math.hypot(x2 - x1, y2 - y1)

#             # Convert distance to volume
#             self.volBar = np.interp(length, [50, 150], [400, 150])
#             self.volPer = np.interp(length, [50, 150], [0, 100])
#             vol = np.interp(length, [50, 150], [minVol, maxVol])
#             volume.SetMasterVolumeLevel(vol, None)

#             # Draw Volume Bar (Left side)
#             cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)
#             cv2.rectangle(img, (50, int(self.volBar)), (85, 400), (0, 255, 0), cv2.FILLED)
#             cv2.putText(img, f'{int(self.volPer)} %', (40, 440),
#                         cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
#             cv2.putText(img, "Volume", (30, 140),
#                         cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

#             if length < 50:
#                 cv2.circle(img, (cx, cy), 10, (0, 255, 255), cv2.FILLED)

#         return img

# # ----------------- Brightness Control (Right Hand Pinch) -----------------
# class BrightnessController:
#     def __init__(self):
#         self.brightnessPer = 0
#         self.brightnessBar = 400

#     def control_brightness(self, img, lmList, hand_label):
#         if lmList and hand_label == "Right":  # Only RIGHT hand for brightness
#             x1, y1 = lmList[4][1], lmList[4][2]
#             x2, y2 = lmList[8][1], lmList[8][2]
#             cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

#             # Draw landmarks
#             cv2.circle(img, (x1, y1), 10, (255, 0, 0), cv2.FILLED)
#             cv2.circle(img, (x2, y2), 10, (255, 0, 0), cv2.FILLED)
#             cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 3)
#             cv2.circle(img, (cx, cy), 10, (255, 0, 0), cv2.FILLED)

#             # Calculate pinch distance
#             length = math.hypot(x2 - x1, y2 - y1)

#             # Convert distance to brightness
#             self.brightnessBar = np.interp(length, [50, 150], [400, 150])
#             self.brightnessPer = np.interp(length, [50, 150], [0, 100])
#             sbc.set_brightness(int(self.brightnessPer))

#             # Draw Brightness Bar (Right side)
#             cv2.rectangle(img, (550, 150), (585, 400), (255, 0, 0), 3)
#             cv2.rectangle(img, (550, int(self.brightnessBar)), (585, 400), (255, 0, 0), cv2.FILLED)
#             cv2.putText(img, f'{int(self.brightnessPer)} %', (530, 440),
#                         cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
#             cv2.putText(img, "Brightness", (510, 140),
#                         cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

#             if length < 50:
#                 cv2.circle(img, (cx, cy), 10, (0, 0, 255), cv2.FILLED)

#         return img

# # ----------------- Main Loop -----------------
# def main():
#     cap = cv2.VideoCapture(0)
#     cap.set(3, 640)
#     cap.set(4, 480)

#     gesture_controller = HandGestureController()
#     volume_controller = VolumeController()
#     brightness_controller = BrightnessController()

#     mp_hands = mp.solutions.hands
#     with mp_hands.Hands(
#         model_complexity=0,
#         min_detection_confidence=0.5,
#         min_tracking_confidence=0.5
#     ) as hands:

#         pTime = 0
#         while True:
#             success, img = cap.read()
#             if not success:
#                 break

#             img = cv2.flip(img, 1)  # Mirror for natural control
#             image_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#             image_rgb.flags.writeable = False
#             results = hands.process(image_rgb)

#             # Swipe Detection
#             gesture_controller.detect_gestures(img, results)

#             if results.multi_hand_landmarks and results.multi_handedness:
#                 for hand_landmarks, hand_handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
#                     lmList = []
#                     h, w, _ = img.shape
#                     for id, lm in enumerate(hand_landmarks.landmark):
#                         lmList.append([id, int(lm.x * w), int(lm.y * h)])

#                     hand_label = hand_handedness.classification[0].label  # "Left" or "Right"

#                     # Volume (Left)
#                     img = volume_controller.control_volume(img, lmList, hand_label)

#                     # Brightness (Right)
#                     img = brightness_controller.control_brightness(img, lmList, hand_label)

#             # FPS Display
#             cTime = time.time()
#             fps = int(1 // (cTime - pTime)) if cTime != pTime else 0
#             pTime = cTime
#             cv2.putText(img, f'FPS: {fps}', (250, 70),
#                         cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 0), 2)

#             cv2.imshow("Hand Control - Swipe + Volume (Left) + Brightness (Right)", img)

#             if cv2.waitKey(1) & 0xFF == ord('q'):
#                 break

#     cap.release()
#     cv2.destroyAllWindows()

# if __name__ == "__main__":
#     main()




"""below is code for swipe gesture as the above code have one problem that is - the brightness and volume but the swipe is not working properly when i want to swipe it triggers the brghtness and volume somwhow. i think its overapping"""


# import cv2
# import mediapipe as mp
# import pyautogui

# # Initialize MediaPipe
# mp_hands = mp.solutions.hands
# mp_drawing = mp.solutions.drawing_utils

# cap = cv2.VideoCapture(0)

# # Variables for swipe
# prev_x = None
# swipe_threshold = 0.05  # Smaller threshold

# # Function to check if hand is open (palm)
# def is_palm_open(hand_landmarks):
#     fingers_extended = []

#     # Thumb (x-coord check)
#     if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
#         fingers_extended.append(True)
#     else:
#         fingers_extended.append(False)

#     # Other fingers
#     finger_tips = [8, 12, 16, 20]
#     finger_pips = [6, 10, 14, 18]

#     for tip, pip in zip(finger_tips, finger_pips):
#         if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[pip].y:
#             fingers_extended.append(True)
#         else:
#             fingers_extended.append(False)

#     return all(fingers_extended)


# with mp_hands.Hands(
#     static_image_mode=False,
#     max_num_hands=2,
#     min_detection_confidence=0.7,
#     min_tracking_confidence=0.7
# ) as hands:

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break

#         # Flip for selfie view
#         frame = cv2.flip(frame, 1)
#         rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#         results = hands.process(rgb)

#         if results.multi_hand_landmarks and results.multi_handedness:
#             for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
#                 label = handedness.classification[0].label

#                 if label == "Right":  # Only right hand
#                     mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

#                     if is_palm_open(hand_landmarks):
#                         x = hand_landmarks.landmark[0].x  # wrist x-coordinate

#                         if prev_x is not None:
#                             diff = x - prev_x

#                             if diff > swipe_threshold:
#                                 print("👉 Swipe Right Detected - Switching Window")
#                                 pyautogui.hotkey("alt", "tab")

#                             elif diff < -swipe_threshold:
#                                 print("👈 Swipe Left Detected - Switching Window")
#                                 pyautogui.hotkey("alt", "shift", "tab")

#                         prev_x = x
#                     else:
#                         prev_x = None  # reset if not open palm

#         cv2.imshow("Palm Swipe Debug", frame)
#         if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
#             break

# cap.release()
# cv2.destroyAllWindows()




"""Below is the code for swipe gesture but head is only used"""


# import cv2
# import mediapipe as mp
# import pyautogui
# import math
# import time

# mp_face_mesh = mp.solutions.face_mesh

# # Thresholds
# tilt_threshold = 10   # degrees of tilt required
# debounce = 1.0        # seconds
# last_action_time = 0

# cap = cv2.VideoCapture(0)

# with mp_face_mesh.FaceMesh(
#     static_image_mode=False,
#     max_num_faces=1,
#     refine_landmarks=True,
#     min_detection_confidence=0.7,
#     min_tracking_confidence=0.7
# ) as face_mesh:

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break

#         frame = cv2.flip(frame, 1)
#         rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         results = face_mesh.process(rgb)

#         overlay = ""
#         if results.multi_face_landmarks:
#             landmarks = results.multi_face_landmarks[0].landmark
#             h, w, _ = frame.shape

#             # Left eye outer (33), right eye outer (263)
#             left_eye = (int(landmarks[33].x * w), int(landmarks[33].y * h))
#             right_eye = (int(landmarks[263].x * w), int(landmarks[263].y * h))

#             # Calculate angle between eyes
#             dx = right_eye[0] - left_eye[0]
#             dy = right_eye[1] - left_eye[1]
#             angle = math.degrees(math.atan2(dy, dx))

#             # Horizontal line reference (0°)
#             now = time.time()
#             if now - last_action_time > debounce:
#                 if angle > tilt_threshold:
#                     overlay = "👈 Head Tilt Left"
#                     print("Head Tilt Left - Switching window")
#                     pyautogui.keyDown('alt')
#                     pyautogui.keyDown('shift')
#                     pyautogui.press('tab')
#                     pyautogui.keyUp('shift')
#                     pyautogui.keyUp('alt')
#                     last_action_time = now

#                 elif angle < -tilt_threshold:
#                     overlay = "👉 Head Tilt Right"
#                     print("Head Tilt Right - Switching window")
#                     pyautogui.keyDown('alt')
#                     pyautogui.press('tab')
#                     pyautogui.keyUp('alt')
#                     last_action_time = now

#             # Draw eyes and line
#             cv2.circle(frame, left_eye, 5, (0, 255, 0), -1)
#             cv2.circle(frame, right_eye, 5, (0, 255, 0), -1)
#             cv2.line(frame, left_eye, right_eye, (0, 0, 255), 2)

#             cv2.putText(frame, f"Angle: {int(angle)}", (30, 100),
#                         cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

#         if overlay:
#             cv2.putText(frame, overlay, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)

#         cv2.imshow("Head Tilt Detection", frame)
#         if cv2.waitKey(1) & 0xFF == 27:  # ESC
#             break

# cap.release()
# cv2.destroyAllWindows()



'''combining all the codes together that is - Code A: swipe gestures for window switching ( head ) + Code B: volume control with finger pinch + code c: brightness conrol system'''

import cv2
import mediapipe as mp
import numpy as np
import pyautogui
import time
import math
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import screen_brightness_control as sbc
import HTM

# ----------------- Audio Setup -----------------
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = interface.QueryInterface(IAudioEndpointVolume)
vol_range = volume.GetVolumeRange()
minVol, maxVol = vol_range[0], vol_range[1]

# ----------------- Volume Control (Left Hand Pinch) -----------------
class VolumeController:
    def __init__(self):
        self.vol, self.volBar, self.volPer = 0, 400, 0

    def control_volume(self, img, lmList, hand_label):
        if lmList and hand_label == "Left":  # Only LEFT hand for volume
            x1, y1 = lmList[4][1], lmList[4][2]
            x2, y2 = lmList[8][1], lmList[8][2]
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

            # Draw landmarks and line
            cv2.circle(img, (x1, y1), 10, (0, 255, 0), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (0, 255, 0), cv2.FILLED)
            cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
            cv2.circle(img, (cx, cy), 10, (0, 255, 0), cv2.FILLED)

            # Calculate pinch distance
            length = math.hypot(x2 - x1, y2 - y1)

            # Convert distance to volume
            self.volBar = np.interp(length, [50, 150], [400, 150])
            self.volPer = np.interp(length, [50, 150], [0, 100])
            vol = np.interp(length, [50, 150], [minVol, maxVol])
            volume.SetMasterVolumeLevel(vol, None)

            # Draw Volume Bar (Left side)
            cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)
            cv2.rectangle(img, (50, int(self.volBar)), (85, 400), (0, 255, 0), cv2.FILLED)
            cv2.putText(img, f'{int(self.volPer)} %', (40, 440),
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
            cv2.putText(img, "Volume", (30, 140),
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

            if length < 50:
                cv2.circle(img, (cx, cy), 10, (0, 255, 255), cv2.FILLED)

        return img

# ----------------- Brightness Control (Right Hand Pinch) -----------------
class BrightnessController:
    def __init__(self):
        self.brightnessPer = 0
        self.brightnessBar = 400

    def control_brightness(self, img, lmList, hand_label):
        if lmList and hand_label == "Right":  # Only RIGHT hand for brightness
            x1, y1 = lmList[4][1], lmList[4][2]
            x2, y2 = lmList[8][1], lmList[8][2]
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

            # Draw landmarks
            cv2.circle(img, (x1, y1), 10, (255, 0, 0), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (255, 0, 0), cv2.FILLED)
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 3)
            cv2.circle(img, (cx, cy), 10, (255, 0, 0), cv2.FILLED)

            # Calculate pinch distance
            length = math.hypot(x2 - x1, y2 - y1)

            # Convert distance to brightness
            self.brightnessBar = np.interp(length, [50, 150], [400, 150])
            self.brightnessPer = np.interp(length, [50, 150], [0, 100])
            sbc.set_brightness(int(self.brightnessPer))

            # Draw Brightness Bar (Right side)
            cv2.rectangle(img, (550, 150), (585, 400), (255, 0, 0), 3)
            cv2.rectangle(img, (550, int(self.brightnessBar)), (585, 400), (255, 0, 0), cv2.FILLED)
            cv2.putText(img, f'{int(self.brightnessPer)} %', (530, 440),
                        cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
            cv2.putText(img, "Brightness", (510, 140),
                        cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

            if length < 50:
                cv2.circle(img, (cx, cy), 10, (0, 0, 255), cv2.FILLED)

        return img

# ----------------- Head Tilt Controller -----------------
class HeadTiltController:
    def __init__(self, tilt_threshold=10, debounce=1.0):
        self.tilt_threshold = tilt_threshold
        self.debounce = debounce
        self.last_action_time = 0
        self.face_mesh = mp.solutions.face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

    def detect_head_tilt(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb)
        overlay = ""

        if results.multi_face_landmarks:
            landmarks = results.multi_face_landmarks[0].landmark
            h, w, _ = frame.shape

            # Left eye outer (33), right eye outer (263)
            left_eye = (int(landmarks[33].x * w), int(landmarks[33].y * h))
            right_eye = (int(landmarks[263].x * w), int(landmarks[263].y * h))

            # Calculate angle
            dx = right_eye[0] - left_eye[0]
            dy = right_eye[1] - left_eye[1]
            angle = math.degrees(math.atan2(dy, dx))

            now = time.time()
            if now - self.last_action_time > self.debounce:
                if angle > self.tilt_threshold:
                    overlay = "👈 Head Tilt Left"
                    print("Head Tilt Left - Switching window")
                    pyautogui.keyDown('alt')
                    pyautogui.keyDown('shift')
                    pyautogui.press('tab')
                    pyautogui.keyUp('shift')
                    pyautogui.keyUp('alt')
                    self.last_action_time = now
                elif angle < -self.tilt_threshold:
                    overlay = "👉 Head Tilt Right"
                    print("Head Tilt Right - Switching window")
                    pyautogui.keyDown('alt')
                    pyautogui.press('tab')
                    pyautogui.keyUp('alt')
                    self.last_action_time = now

            # Draw eyes and line
            cv2.circle(frame, left_eye, 5, (0, 255, 0), -1)
            cv2.circle(frame, right_eye, 5, (0, 255, 0), -1)
            cv2.line(frame, left_eye, right_eye, (0, 0, 255), 2)
            cv2.putText(frame, f"Angle: {int(angle)}", (30, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        if overlay:
            cv2.putText(frame, overlay, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)

        return frame

# ----------------- Main Loop -----------------
def main():
    cap = cv2.VideoCapture(0)
    cap.set(3, 640)
    cap.set(4, 480)

    volume_controller = VolumeController()
    brightness_controller = BrightnessController()
    head_tilt_controller = HeadTiltController()

    mp_hands = mp.solutions.hands
    with mp_hands.Hands(
        model_complexity=0,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ) as hands:

        pTime = 0
        while True:
            success, img = cap.read()
            if not success:
                break

            img = cv2.flip(img, 1)  # Mirror for natural control
            image_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            image_rgb.flags.writeable = False
            results = hands.process(image_rgb)

            # Head Tilt Detection
            img = head_tilt_controller.detect_head_tilt(img)

            if results.multi_hand_landmarks and results.multi_handedness:
                for hand_landmarks, hand_handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
                    lmList = []
                    h, w, _ = img.shape
                    for id, lm in enumerate(hand_landmarks.landmark):
                        lmList.append([id, int(lm.x * w), int(lm.y * h)])

                    hand_label = hand_handedness.classification[0].label  # "Left" or "Right"

                    # Volume (Left)
                    img = volume_controller.control_volume(img, lmList, hand_label)

                    # Brightness (Right)
                    img = brightness_controller.control_brightness(img, lmList, hand_label)

            # FPS Display
            cTime = time.time()
            fps = int(1 // (cTime - pTime)) if cTime != pTime else 0
            pTime = cTime
            cv2.putText(img, f'FPS: {fps}', (250, 70),
                        cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 0), 2)

            cv2.imshow("Hand Control - Head Tilt + Volume (Left) + Brightness (Right)", img)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()

