import os
import tensorflow as tf

# Simulate main.py resolution logic
# In main.py: base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Since check_model.py is also in backend, it should be the same.
base_dir = os.path.dirname(os.path.dirname(os.path.abspath('main.py')))
model_path = os.path.join(base_dir, 'model', 'skimlit_model')

print(f"Resolved Path: {model_path}")
print(f"Exists: {os.path.exists(model_path)}")

if os.path.exists(model_path):
    print("Files in model path:")
    print(os.listdir(model_path))

try:
    print("Attempting to load model...")
    model = tf.keras.models.load_model(model_path)
    print("Load Success")
except Exception as e:
    print(f"Load Error: {e}")
    import traceback
    traceback.print_exc()
