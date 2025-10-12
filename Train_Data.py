from PIL import Image
import cv2
import os
import numpy as np
from tkinter import messagebox




def train_classifier():
    try:
        data_dir=("Data")
        path=[os.path.join(data_dir,file) for file in os.listdir(data_dir)]
        faces=[]
        ids=[]
        for image in path:
            img=Image.open(image).convert('L') #Gray scale conversion
            imageNp=np.array(img,'uint8')
            id=int(os.path.split(image)[1].split('.')[1])
            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training",imageNp)
            cv2.waitKey(1)==13

        ids=np.array(ids)
        #Train the classifier  
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces,ids)
        #clf.train(faces,np.array(ids))
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
    except Exception as es:
            messagebox.showerror("Error",f"Due To:{str(es)}")    

    
if __name__== "__main__":
    train_classifier()