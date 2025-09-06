import cv2 
from utils import get_parking_spots_bboxes

mask_path = r'D:\AI\project\Parking_Car_Slot\mask_crop.png'
video_path = r'D:\AI\project\Parking_Car_Slot\parking_crop.mp4'

cap = cv2.VideoCapture(filename=video_path)
mask = cv2.imread(mask_path, 0)

connected_components = cv2.connectedComponentsWithStats(mask, 4, cv2.CV_32S)
spots = get_parking_spots_bboxes(connected_components)
ret = True



# Hien thi video
while ret:
    ret, frame = cap.read()

    for spot in spots:
        x1, y1, w, h = spot
        frame = cv2.rectangle(frame, (x1, y1), (x1+w, y1+h), (0, 0, 255), thickness=3)
    cv2.imshow('frame', frame)
    if cv2.waitKey(25) & 0xff == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()