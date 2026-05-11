# Task 4: Sign Language Detection
# Description: Predict sign language words, operational 6PM-10PM.

import cv2
import tkinter as tk
from tkinter import filedialog, messagebox
from datetime import datetime

class SignDetector:
    def __init__(self):
        # Placeholder model
        pass

    def is_operational(self):
        now = datetime.now()
        return 18 <= now.hour < 22  # 6PM to 10PM

    def detect_from_image(self, image_path):
        if not self.is_operational():
            return "Model operational only from 6 PM to 10 PM"

        img = cv2.imread(image_path)
        # Mock detection
        word = "hello"  # Placeholder
        return f"Detected word: {word}"

    def detect_real_time(self):
        if not self.is_operational():
            messagebox.showerror("Error", "Model operational only from 6 PM to 10 PM")
            return

        cap = cv2.VideoCapture(0)
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Mock detection
            cv2.putText(frame, "Detected: hello", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            cv2.imshow('Sign Language Detection', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Sign Language Detector")
        self.detector = SignDetector()

        self.btn_load = tk.Button(root, text="Load Image", command=self.load_image)
        self.btn_load.pack()

        self.btn_detect_img = tk.Button(root, text="Detect from Image", command=self.detect_image)
        self.btn_detect_img.pack()

        self.btn_real_time = tk.Button(root, text="Real-time Detection", command=self.real_time)
        self.btn_real_time.pack()

        self.label_result = tk.Label(root, text="")
        self.label_result.pack()

        self.image_path = None

    def load_image(self):
        self.image_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png")])

    def detect_image(self):
        if self.image_path:
            result = self.detector.detect_from_image(self.image_path)
            self.label_result.config(text=result)
        else:
            messagebox.showerror("Error", "Please load an image first")

    def real_time(self):
        self.detector.detect_real_time()

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()