<<<<<<< HEAD
# 🎛️ Gesture & Head Tilt Control System

A computer vision project that enables users to **control system volume, screen brightness, and application switching** using **hand gestures and head tilt movements**. This project combines **OpenCV**, **MediaPipe**, **PyAutoGUI**, and **PyCaw** to create a futuristic, touch-free control system.

---

## ✨ Features

* 🖐️ **Volume Control (Left Hand Pinch)**

  * Pinch gesture with the **left hand** adjusts system volume.
  * Live percentage display and smooth volume bar.

* 🤚 **Brightness Control (Right Hand Pinch)**

  * Pinch gesture with the **right hand** adjusts screen brightness.
  * On-screen brightness bar with real-time updates.

* 🙂 **Head Tilt Control**

  * Tilt head **left** → Switch applications (Alt + Shift + Tab).
  * Tilt head **right** → Cycle applications (Alt + Tab).

* 🎥 **Live Feedback**

  * Real-time FPS counter.
  * Visual overlays for gestures, volume/brightness bars, and tilt detection.

---

## 🛠️ Tech Stack

* [Python 3.10+](https://www.python.org/)
* [OpenCV](https://opencv.org/) - Image processing
* [MediaPipe](https://developers.google.com/mediapipe) - Hand & face mesh detection
* [PyAutoGUI](https://pyautogui.readthedocs.io/) - Keyboard automation
* [PyCaw](https://github.com/AndreMiras/pycaw) - Audio control
* [screen-brightness-control](https://pypi.org/project/screen-brightness-control/) - Adjust brightness

---

## 📦 Installation

Clone this repository and install the dependencies:

```bash
git clone https://github.com/your-username/gesture-headtilt-control.git
cd gesture-headtilt-control

# Create and activate virtual environment (optional)
python -m venv venv
venv\Scripts\activate   # On Windows

# Install dependencies
pip install -r requirements.txt
```

**requirements.txt** should contain:

```
opencv-python
mediapipe
numpy
pyautogui
pycaw
screen-brightness-control
comtypes
```

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

Controls:

* **Pinch Left Hand (Thumb + Index)** → Adjust Volume
* **Pinch Right Hand (Thumb + Index)** → Adjust Brightness
* **Tilt Head Left** → Switch Window (Alt + Shift + Tab)
* **Tilt Head Right** → Cycle Window (Alt + Tab)
* Press **Q** to quit.

---

## 📸 Demo Screenshots

*(Add screenshots/GIFs of volume, brightness, and head tilt detection here)*

---

## 🚀 Future Improvements

* Add gesture for **media control (play/pause, next/previous)**.
* Multi-monitor brightness adjustment.
* More robust face tilt detection with calibration.

---

## 🤝 Contributing

Pull requests are welcome! Feel free to open issues for bugs or feature requests.

---

## 📜 License

This project is licensed under the **MIT License**.

---

Made with ❤️ using Python, OpenCV & MediaPipe.
=======
# gesture-based-windows-control
>>>>>>> 0b663757b8a5d63995ee0ed1ee41d478e9581d20
