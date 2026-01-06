import tensorflow as tf
try:
    print(f"TensorFlow Version: {tf.__version__}")
    import keras
    print(f"Keras Version: {keras.__version__}")
except Exception as e:
    print(f"Error checking versions: {e}")
