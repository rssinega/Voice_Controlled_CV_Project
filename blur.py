# import speech_recognition as sr
# import cv2
# r=sr.Recognizer()

# with sr.Microphone() as source:
#     print("Speak Something..")
#     audio= r.listen(source)
# try:
#     text=r.recognize_google(audio)
#     print("you said:",text)

#     if "open image" in text:
#        img=cv2.imread(r"C:\Users\srs11\Downloads\VOICE_CV_PROJECT\flower.jpg.jpg")
#        cv2.imshow("Flower Image",img)
#     elif "blur" in text:
#         img=cv2.imread(r"C:\Users\srs11\Downloads\VOICE_CV_PROJECT\flower.jpg.jpg")
#         blurred=cv2.GaussianBlur(img,(15,15),0)
#         cv2.imshow("Blur Image",blurred)

#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
# except:
#     print("Sorry,I cound not understand")


# save image

import speech_recognition as sr
import cv2
r=sr.Recognizer()

with sr.Microphone() as source:
    print("Speak Something..")
    audio= r.listen(source)
try:
    text=r.recognize_google(audio).lower()
    print("you said:",text)

    if "open image" in text:
       img=cv2.imread(r"C:\Users\srs11\Downloads\VOICE_CV_PROJECT\flower.jpg.jpg")
       cv2.imshow("Flower Image",img)
    elif "save image" in text or "grey" in text:
        img=cv2.imread(r"C:\Users\srs11\Downloads\VOICE_CV_PROJECT\flower.jpg.jpg")
        cv2.imread("saved_flower.jpg",img)
        print("Image saved successfully")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
except:
    print("Sorry,I cound not understand")
