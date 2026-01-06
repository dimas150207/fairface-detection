try:
    import tensorflow as tf
    print(f"TensorFlow Version: {tf.__version__}")
    print(f"Keras attribute: {hasattr(tf, 'keras')}")
except Exception as e:
    print(f"TensorFlow Import Failed: {e}")

try:
    import keras
    print(f"Keras Version: {keras.__version__}")
except Exception as e:
    print(f"Keras Import Failed: {e}")

try:
    import numpy as np
    print(f"Numpy Version: {np.__version__}")
except Exception as e:
    print(f"Numpy Import Failed: {e}")
