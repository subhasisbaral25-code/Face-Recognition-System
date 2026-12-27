# Face-Recognition-System
An end-to-end Python Face Recognition System built with OpenCV, Haar Cascades, and CNNs. Scaling from single- to multi-user identification, its login-protected desktop GUI streamlines webcam dataset capture, preprocessing, model training, and real-time inference—supporting batch image prediction, video analysis, live feeds, and audio pronunciation.

## Part 1: Dataset Generation

`generate_dataset.py` captures 200 grayscale face samples (`200x200`) from your webcam using OpenCV's Haar Cascade (`haarcascade_frontalface_default.xml`) and saves them to the `dataset/` directory.

Important: Create a dataset folder in your main folder

### Setup & Requirements
* **Python 3.x** (run natively on Windows/macOS/Linux; WSL does not support webcam access by default)
* **OpenCV Contrib** (required for `CascadeClassifier` and face recognition modules):
  ```bash
  pip install opencv-contrib-python
  
For execution: python generate_dataset.py  
For second person update id=2.