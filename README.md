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

## Part 3: Real-Time Face Recognition

`detect_face.py` captures live video from the webcam, detects faces using the Haar Cascade classifier, and identifies known individuals using the trained LBPH model saved in `classifier.xml`.

### How It Works
1. **Load Models:** Loads `haarcascade_frontalface_default.xml` for face detection and reads the trained LBPH recognizer from `classifier.xml`.
2. **Capture & Detect:** Reads frames from the default webcam (`cv2.VideoCapture(0)`), converts each frame to grayscale, and locates faces using `detectMultiScale` (`scaleFactor=1.1`, `minNeighbors=10`).
3. **Predict & Calculate Confidence:** Crops each detected face, runs `clf.predict()`, draws a white bounding box around it, and converts the prediction distance to a percentage score with `int(100 * (1 - pred / 300))`.
4. **Label Faces:** Displays the matched name above the bounding box when `confidence > 77` (`1` → `Subhasis`, `2` → `Ayush`); otherwise, labels the face as `UNKNOWN`.
5. **Exit:** Press **Enter** (ASCII `13`) to close the `"Face Detection"` window and release the webcam.

### Requirements

```bash
pip install opencv-contrib-python
```

### How to Run
Make sure `haarcascade_frontalface_default.xml` and the generated `classifier.xml` (from Part 2) are in your project directory, then run:

```bash
python detect_face.py
```

> **Note:** Update the `cv2.CascadeClassifier(...)` file path in `detect_face.py` if running this project on a different machine or folder location.

## Tkinter GUI Form

This script builds a `500×500` desktop window titled **"Graphical User Interface"** using Python's built-in **Tkinter** library, demonstrating core form widgets positioned with absolute coordinates (`.place()`).

### How It Works
1. **Create Window:** Initializes the main Tkinter window (`tk.Tk()`), sets the title to `"Graphical User Interface"`, and fixes the size to `500x500`.
2. **Text Inputs:** Adds `tk.Label` and `tk.Entry` pairs (`width=30`, `bd=5`) for **Name**, **Address**, and **Age**.
3. **Dropdown Menu:** Uses `ttk.Combobox` for **Country** with options `("Nepal", "Russia", "India")`, defaulting to `"Nepal"` (`current(0)`).
4. **Selection Controls:**
   * **Hobbies:** Two `Checkbutton` widgets (`Playing`, `Studying`) linked to separate `IntVar()` variables (`var1`, `var2`).
   * **Gender:** Three `tk.Radiobutton` widgets (`Male`, `Female`, `Other`) sharing a single `IntVar()` (`var`) with values `1`, `2`, and `3`.
5. **Multi-Line & Numeric Inputs:** Adds a `scrolledtext.ScrolledText` box for **Comment** (pre-filled with `'write some comment'`) and a `tk.Spinbox` (`from_=0` to `100`) for **Percentage**.
6. **Submit Action:** Displays an orange **Submit** button (`fg="red"`) that triggers `btn_clicked()`, opening a `messagebox.showinfo()` popup with `'You click Submit Button'`.

### Requirements

`tkinter`, `tkinter.ttk`, `tkinter.scrolledtext`, and `tkinter.messagebox` are included in Python's standard library on Windows—no extra `pip install` command is required.

```bash
python --version
```

### How to Run
Replace `Tkinter_basic.py` with your actual script filename, then run:

```bash
python Tkinter_basic.py
```

> **Note:** Several labels, entry boxes, and selection widgets reuse variable names (`l1`, `t1`, `c1`, `r1`), and the commented lines show alternative `.grid()` and `.pack()` layouts. Give each input widget a unique variable name if you later want to read its value inside `btn_clicked()` using `.get()`.

## Part 4: Face Recognition System GUI

This script combines **dataset generation**, **LBPH model training**, and **real-time face recognition** into a single `800×200` desktop application built with **Tkinter**, **OpenCV**, **Pillow**, and **NumPy**.

### How It Works
1. **User Input Form:** Displays labeled `tk.Entry` fields (`width=50`, `bd=5`) for **Name**, **Age**, and **Address**, arranged using `.grid()`.
2. **Generate Dataset (`b3`):** Validates that all three fields are filled; captures up to `200` cropped grayscale face images (`200×200`) from the webcam using the Haar Cascade classifier and saves them as `dataset/user.<id>.<img_id>.jpg`. Press **Enter** (`13`) to stop early.
3. **Training (`b1`):** Loads every image in `dataset/` in grayscale, extracts the numeric user ID from each filename, trains OpenCV's **LBPH Face Recognizer**, and writes the model to `classifier.xml`.
4. **Detect Face (`b2`):** Reads `classifier.xml`, opens the webcam, detects faces, calculates confidence with `int(100 * (1 - pred / 300))`, and displays the matched name (`1` → `Subhasis`, `2` → `Ayush`) when `confidence > 77`, or `UNKNOWN` otherwise. Press **Enter** (`13`) to close the webcam window.
5. **Exit (`b_exit`):** Prompts a confirmation dialog (`messagebox.askyesno`) and calls `window.destroy()` to close the application cleanly.

### Button Layout
All four action buttons sit on `row=4` with `padx=10, pady=10`:
* **Training** (Indigo) — `column=0`
* **Detect Face** (Green) — `column=1`
* **Generate Dataset** (Orange) — `column=2`
* **Exit** (Red) — `column=3`

### Requirements

```bash
pip install opencv-contrib-python pillow numpy
```

*(Tkinter and `messagebox` are included with standard Python installations on Windows.)*

### How to Run
Make sure `haarcascade_frontalface_default.xml` and your `dataset/` folder are available at the configured paths, then replace `gui.py` with your actual filename and run:

```bash
python GUI_face_recognizer.py
```

> **Note:** Update the hardcoded `C:\Users\KIIT\Desktop\GITDEMO\Face-Recognition-System\...` paths in `train_classifier()`, `detect_face()`, and `generate_dataset()` if running this project from a different folder or machine.