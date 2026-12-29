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

## Part 2: Training the Classifier

`train_the_classifier.py` reads the face samples stored in the `dataset/` directory, maps each image to its numeric user ID, and trains an **LBPH (Local Binary Patterns Histograms)** face recognition model. Once trained, the model is saved as `classifier.xml`.

### How It Works
1. **Load & Convert:** Reads every image in `dataset/`, converts it to grayscale using Pillow (`convert('L')`), and transforms it into a `uint8` NumPy array.
2. **Extract IDs:** Splits each filename (e.g., `user.1.1.jpg`) to extract the user ID as an integer.
3. **Train Model:** Passes the face arrays and integer IDs into OpenCV's `cv2.face.LBPHFaceRecognizer_create()`, which analyzes local facial textures across a pixel grid as histograms.
4. **Save Classifier:** Exports the trained model to `classifier.xml` for use during real-time recognition.

### Requirements

```bash
pip install opencv-contrib-python
```

```bash
pip install numpy
```

```bash
pip install pillow
```

### How to Run
Make sure your `dataset/` folder contains captured face images from Part 1, then run:

```bash
python train_the_classifier.py
```

This generates `classifier.xml` in your project root directory within a few seconds.