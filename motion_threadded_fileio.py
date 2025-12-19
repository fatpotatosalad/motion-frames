import keyboard as k
import cv2, imutils, ctypes
import time, os
from datetime import datetime as d
import multiprocessing
import numpy as np

class ProcVid:
    def file_writer(self, shared_array):
        fourcc = cv2.VideoWriter_fourcc(*'FFV1')
        motion_vid = cv2.VideoWriter('C:/Users/rawce/Desktop/out.avi', fourcc, float(30), (1920, 1080))
        while True:
            if len(shared_array) != 0:
                for i, x in enumerate(shared_array):
                    motion_vid.write(x)
                    shared_array.pop(i)
    def men(self, shared_array):
        cap = cv2.VideoCapture("C:/Users/rawce/Desktop/Tame Impala - The Less I Know The Better (Official Video) [sBzrzS1Ag_g].webm") #cv2.VideoCapture('rtsp://116.126.51.94:8080/h264_ulaw.sdp')
        cap.set(cv2.CAP_PROP_BUFFERSIZE, 2)
        _, pre_fr = cap.read()
        pre_fr = cv2.cvtColor(pre_fr, cv2.COLOR_BGR2GRAY)
        pressed = False
        paused = False
        while cap.isOpened():
            key = cv2.waitKey(1)
            if key == ord('q'):
                print('\n')
                exit()
            t1 = time.time_ns()
            dtime = d.now().strftime('%Y-%b-%d %H:%M:%S')
            if key == ord('p'):
                paused = True
            stat = "  unpaused  "    
            if not paused:
                _, frame = cap.read()
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                frame_diff = cv2.absdiff(pre_fr, gray)
                thresh = cv2.threshold(frame_diff, 50, 255, cv2.THRESH_BINARY)[1]
                size2 = (960,540)##(960,720)#(1920,1080)#
                comp = cv2.resize(thresh,size2,interpolation = cv2.INTER_AREA)
                #cv2.imshow('computer vision', comp)
                thresh = cv2.dilate(thresh, None, iterations=15)
                cv2.imshow('computer vision', cv2.resize(thresh,size2,interpolation = cv2.INTER_AREA))
                cnts = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                cnts = imutils.grab_contours(cnts)
                cnts = [x for x in cnts if cv2.contourArea(x) > 1000]
                if cnts:
                    mot_tim = time.time_ns()
                    shared_array.append(frame)
                    time.sleep(0.0025)#cv2.putText(frame, dtime, (0,20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1))
                    mot_tim_fin = time.time_ns()
                    print(f'[ File write Delay: {int( (mot_tim_fin-mot_tim) / 10**6 ):03d}ms ]', end ='   ')
                if cnts and not pressed:
                    #k.send("space")
                    #k.send('windows+m')
                    pressed = True
                    tim_pr = int(str(time.time_ns())[:5])
                for  c in cnts:
                    (x,y,w,h) = cv2.boundingRect(c)
                    cv2.rectangle(frame, (x,y),(x+w,y+h),(0,255,0),2)
                size1 = (960,540)#(960,720) 
                vf = cv2.resize(frame,size1,interpolation = cv2.INTER_AREA)
                cv2.imshow('Feeds', np.concatenate((vf, cv2.cvtColor(comp, cv2.COLOR_GRAY2BGR)), axis=1) )
                #v2.putText(vf, dtime, (0,20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1))
                t2 = time.time_ns()
                if pressed:
                    if int(str(t2)[:10]) - tim_pr > 20:
                        pressed = False
                latency = round((t2-t1)/1000000,2)
                cnts_len = len(cnts)
                if cnts_len:
                    stat = "   motion   "
                print(f"[{stat}]   [ {cnts_len:03d} chgs ]   [ Process Time: {round(latency):03d} ms ]",end=30*' '+'\r')
                cnts = None
                frame = None
                pre_fr = gray
            if paused:
                while cv2.waitKey(1) != ord('c'):
                    stat = "   paused   "
                    latency = 0
                    cnts_len = 0
                    print(f"[{stat}]   [ {cnts_len:03d} chgs ]   [ Process Time: {round(latency):03d} ms ]",end=30*' '+'\r')
                    time.sleep(1)
                stat = "unpausing..."
                print(f"[{stat}]   [ {cnts_len:03d} chgs ]   [ Process Time: {round(latency):03d} ms ]",end=30*' '+'\r')
                paused = False
                break            
        self.men()

if __name__ == "__main__":
    try:
        e = ProcVid()
        shared_array = multiprocessing.Manager().list()
        the_pr = multiprocessing.Process(target=e.file_writer, args=(shared_array,))
        the_pr.start()
        e.men(shared_array)
        the_pr.join()
    except KeyboardInterrupt:
        print('\n')