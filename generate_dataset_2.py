import cv2

def generate_dataset():
    face_classifier = cv2.CascadeClassifier(r"C:\Users\KIIT\OneDrive\Desktop\GitDemo\Face-Recognition-System\haarcascade_frontalface_default.xml")
    
    if face_classifier.empty():
        print("Error: XML file not loaded!")
    else:
        print("Success: Face classifier loaded!")
    def face_cropped(img):
        #converts image into grayscale
        gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)   
        faces=face_classifier.detectMultiScale(gray,1.3,5)
        #scaling factor=1.3
        #Minimum neighbor=5
        if faces is ():
            return None
        for(x,y,w,h) in faces:# w-width,h-height
            cropped_face=img[y:y+h,x:x+w]
        return cropped_face   
    cap=cv2.VideoCapture(0)# 0 means your webcam 1 or -1 for external webcam 
    id=2
    img_id=0 #Image Id for authorized person

    while True:
        ret,frame=cap.read()#it give two values 1. return 2.frame
        if face_cropped(frame) is not None:
            img_id+=1
            face=cv2.resize(face_cropped(frame),(200,200))# (200,200) is the size of the cropped image
            face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
            file_name_path="dataset/user."+str(id)+"."+str(img_id)+".jpg"
            cv2.imwrite(file_name_path,face)
            cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,1,(0,255,0),2)
            # (50,50) is the origin point from where text is to be written
            # font scale =1
            # thickness=2

            cv2.imshow("Cropped face",face)
            if cv2.waitKey(1)==13 or int(img_id)==200:
                break
    cap.release()
    cv2.destroyAllWindows()
    print("Collecting Samples is Completed....")
generate_dataset()            