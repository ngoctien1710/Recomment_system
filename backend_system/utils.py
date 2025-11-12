import sys
import os

folder_class_system_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "class_system"))
folder_utils_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "utils"))

if folder_class_system_path not in sys.path:
    sys.path.append(folder_class_system_path)
if folder_utils_path not in sys.path:
    sys.path.append(folder_utils_path)
