import keyboard as k
import cv2, imutils
import time, subprocess #, psutil
from datetime import datetime as d

def men():
    file_name = d.now().strftime('%Y-%b-%d--%H-%M-%S')
    time_stamps = open(f'D:/bck_frm_wn11/the_bck/Desktop/python/motion_detection/media/{file_name}.txt','w')
    time_stamps.write(str(time.time_ns())[:10]+'\n')
    #ip = '116.126.51.94'
    #cap = cv2.VideoCapture(f'rtsp://{ip}:8080/h264_ulaw.sdp')
    cap = cv2.VideoCapture(0)
    #pid = subprocess.Popen(['ffmpeg','-i', f'http://{ip}:8080/audio.wav', f'D:/bck_frm_wn11/the_bck/Desktop/python/motion_detection/media/{file_name}.opus']).pid #, creationflags=subprocess.DETACHED_PROCESS
    time_stamps.write(str(time.time_ns())[:10]+'\n')
    #print(pid)
    fourcc = cv2.VideoWriter_fourcc(*'AVC1') #*'FFV1' lossless
    motion_vid = cv2.VideoWriter(f'D:/bck_frm_wn11/the_bck/Desktop/python/motion_detection/media/{file_name}.mp4', fourcc, float(30), (1920, 1080))
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    _, pre_fr = cap.read()
    pre_fr = cv2.cvtColor(pre_fr, cv2.COLOR_BGR2GRAY)
    frame_diff = None
    pressed = False
    paused = False
    while cap.isOpened():
        key = cv2.waitKey(1)
        if key == ord('q'):
            print('\n')
            cap.release()
            motion_vid.release()
            time_stamps.close()
            #for proc in psutil.process_iter():
            #    if proc.name() == 'ffmpeg.exe' and proc.pid == pid:
            #        proc.kill()
            exit()
        t1 = time.time_ns()
        #dtime = d.now().strftime('%Y-%b-%d %H:%M:%S')
        if key == ord('p'):
            paused = True
        stat = "  unpaused  "    
        if not paused:
            try:
                _, frame = cap.read()
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                frame_diff = cv2.absdiff(pre_fr, gray)
                thresh = cv2.threshold(frame_diff, 50, 200, cv2.THRESH_BINARY)[1]
                size2 = (480,270)#(960,540)#(960,720)#(1920,1080)#
                comp = cv2.resize(thresh,size2,interpolation = cv2.INTER_AREA)
                cv2.imshow('computer vision', comp)
                thresh = cv2.dilate(thresh, None, iterations=5)
                #cv2.imshow('computer vision', cv2.resize(thresh,size2,interpolation = cv2.INTER_AREA))
                cnts = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                cnts = imutils.grab_contours(cnts)
                cnts = [x for x in cnts if cv2.contourArea(x) > 2000]
                if cnts and not pressed:
                    #k.send("space")
                    #k.send('windows+m')
                    pressed = True
                    tim_pr = int(str(time.time_ns())[:10])
                    time_stamps.write(str(tim_pr)+'\n')
                #if cnts and pressed:
                #    motion_vid.write(frame)#cv2.putText(frame, dtime, (0,20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1))
                t2 = time.time_ns()
                if pressed:
                    tim_dif = int(str(t2)[:10]) - tim_pr
                    if tim_dif < 20:
                        motion_vid.write(frame)
                    if tim_dif > 20:
                        pressed = False
                cnts_len = len(cnts)
                if cnts_len:
                    stat = "   motion   "
                if pressed and tim_dif < 20:
                    stat = "   writing  "
                for c in cnts:
                    (x,y,w,h) = cv2.boundingRect(c)
                    cv2.rectangle(frame, (x,y),(x+w,y+h),(0,255,0),2)
                size1 = (960,540)#(480,270)#(960,720) 
                vf = cv2.resize(frame,size1,interpolation = cv2.INTER_AREA)
                cv2.imshow('video feed', vf)#v2.putText(vf, dtime, (0,20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1))
                fin_t = time.time_ns()
                latency = int((fin_t-t1)/10**6)
                print(f"[{stat}]   [ {cnts_len:03d} chgs ]   [ Process Time: {round(latency):03d} ms ]",end=30*' '+'\r')
                cnts = None
                frame = None
                pre_fr = gray
            except Exception:
                cap.release()
                motion_vid.release()
                time_stamps.close()
                #for proc in psutil.process_iter():
                #    if proc.name() == 'ffmpeg.exe' and proc.pid == pid:
                #        proc.kill()
                break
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
    men()

if __name__ == "__main__":
    try:
        men()
    except KeyboardInterrupt:
        print('\n')