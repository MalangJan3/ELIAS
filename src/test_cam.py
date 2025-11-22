import cv2


def test_camera():
    print("Attempting to open webcam...")

    # 0 usually refers to the default webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Error: Could not open webcam.")
        return

    # Read one frame
    ret, frame = cap.read()

    if ret:
        print("✅ Success! Webcam is working. Capturing a test image...")

        # Save the image to prove it worked
        cv2.imwrite("test_capture.jpg", frame)
        print("Saved 'test_capture.jpg' to your project folder.")
    else:
        print("❌ Error: Webcam opened, but could not read frame.")

    # Release the camera so other apps can use it
    cap.release()


if __name__ == "__main__":
    test_camera()