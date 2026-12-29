import numpy as np
from PIL import Image
import os
import cv2

def train_classifier(dataset_dir):
    #giving each image a separate path 
    path=[os.path.join(dataset_dir,f) for f in os.listdir(dataset_dir)]
    faces=[]
    ids=[]

    for image in path:
        img = Image.open(image).convert('L')#Another way to convert image to grayscale
        imageNp=np.array(img,'uint8')#array conversion from image
        # For the Split operation
        #C:\Users\KIIT\Desktop\GITDEMO\Face-Recognition-System\dataset->image[0]
        #\user.1.1 ->image [1]

        #\user. -> split(image[0])
        #1 -> split(image[1])
        #1 -> split(image[2])
        id = int(os.path.split(image)[1].split(".")[1])

        faces.append(imageNp)
        ids.append(id)
    ids =np.array(ids)

#train the classifier and save it
    """
    LBPH (Local Binary Patterns Histograms) is a lightweight face 
    recognition algorithm built into OpenCV (cv2.face.LBPHFaceRecognizer_create()). 
    Instead of analyzing an entire face at once, it breaks a grayscale face 
    image into a grid and compares each pixel to its immediate neighbors to 
    capture local facial textures as histograms.
    """
    clf=cv2.face.LBPHFaceRecognizer_create()
    clf.train(faces,ids)
    clf.write("classifier.xml")
train_classifier("dataset")        