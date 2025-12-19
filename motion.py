import keyboard as k
import cv2, imutils, time

class MotionDetection:
    def __init__(self, source):
        self.cap = cv2.VideoCapture(source)
        self.frame_diff = None
        self.pressed = False
        self.paused = False
        self.previous_frame = None
        self.movements = None
        self.time1 = 0
        self.time2 = 0

    def key_listeners(self):
        key = cv2.waitKey(1)
        if key == ord('q'):
            exit()
        if key == ord('p'):
            self.latency = 0
            self.movements = 0
            while cv2.waitKey(1) != ord('c'):
                time.sleep(1)

    def pause_minimize(sellf):
        pass
        #k.send("space")
        #k.send("windows+m")

    def show_status(self,type):
        if type == 1:
            stat = "  unpaused  "
        if type == 2:
            stat = "   paused   "
        if type == 3:
            stat = "unpausing..."
        if type == 4:
            stat = "   motion   "
        print(f"[{self.stat}]   [ {self.movements:03d} chgs ]   [ Latency: {round(self.latency):03d} ms ]",end='     \r')

    def calculate_latency(self):
        self.latency = round((self.time2 - self.time1) / 1000000, 2)

    def update_latency_time(self, type):
        if type == 1:
            self.time1 = time.time_ns()
        if type == 2:
            self.time2 = time.time_ns()
    
    def get_gray_frame(self):
        _, frame = self.cap.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return(gray)
    
    def get_frame_difference_dilated(self, previous_frame, current_frame):
        frame_difference = cv2.absdiff(previous_frame, current_frame)
        threshold = cv2.threshold(frame_difference, 50 , 200, cv2.THRESH_BINARY)[1]
        return cv2.dilate(threshold, None, iterations=3)
    
    def find_contours(self, threshold_list):
        contours = cv2.findContours(threshold_list.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        contours = imutils.grab_contours(contours)
        contours = [ x for x in contours if cv2.contourArea(x) > 50000 ]
        self.movements = len(contours)
        return contours
    


if __name__ == "__main__":
    mot = MotionDetection(0)#'http://192.168.1.10:8080/video'
    previous_frame = mot.get_gray_frame()
    while mot.cap.isOpened():
        mot.key_listeners()
        mot.update_latency_time(1)
        current_frame = mot.get_gray_frame()
        threshhold = mot.get_frame_difference_dilated(previous_frame, current_frame)
        mot.find_contours(threshhold)