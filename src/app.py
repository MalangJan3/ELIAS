import vision  # This imports the file we just created


def main():
    print("ELIAS System Starting...")

    # Test the vision module import
    print("Testing Vision Module...")
    result = vision.detect_face()

    # Print the result to prove it worked
    print(f"Vision Result: {result}")


if __name__ == "__main__":
    main()