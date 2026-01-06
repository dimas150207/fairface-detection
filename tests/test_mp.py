try:
    import mediapipe as mp
    print("import mediapipe as mp: SUCCESS")
    try:
        print(f"mp.solutions: {mp.solutions}")
    except AttributeError:
        print("mp.solutions: FAILED (AttributeError)")

    import mediapipe.solutions
    print("import mediapipe.solutions: SUCCESS")
    print(f"mediapipe.solutions: {mediapipe.solutions}")
    
    from mediapipe.python.solutions import face_detection
    print("from mediapipe.python.solutions import face_detection: SUCCESS")

except Exception as e:
    print(f"Error: {e}")
