import cv2
import multiprocessing as mul
import imutils
import time, datetime, ctypes

def initalize_video():
    fourcc = cv2.VideoWriter_fourcc(*'FFV1')
    output_video = cv2.VideoWriter('C:/Users/raw/Desktop/python/test_test.avi', fourcc, float(30), (1900, 1080))
    return output_video

def initalize_source():
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    _, first_frame = cap.read()
    first_frame = cv2.cvtColor(first_frame, cv2.COLOR_BGR2GRAY)
    first_frame = cv2.resize(first_frame,(640, 480),interpolation = cv2.INTER_AREA)
    return cap, first_frame

def quit_fn(cap, output_video):
    cap.release()
    output_video.release()
    exit()

def pause(cap):
    cap.release()
    initalize_source()

def check_keypress(cap, output_video):
    pressed_key = chr( cv2.waitKey(1) & 0xFF )
    if pressed_key == 'q':
        quit_fn(cap, output_video)
    if pressed_key == 'p':
        pause(cap)

def find_contours(cap, output_video, prev_frame, cur_frame):
    diff = cv2.absdiff(prev_frame, cur_frame)
    thresh = cv2.threshold(diff, 50, 200, cv2.THRESH_BINARY)[1]
    thresh = cv2.dilate(thresh, None, iterations=10)
    check_keypress(cap, output_video)
    cnts = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cnts = [x for x in imutils.grab_contours(cnts) if cv2.contourArea(x) > 30000]
    return cnts

def show_data(time1, time2):
    delay = f'{int((time2 - time1) / 10**6 ):03d} ms'

def main_loop(cap, output_video, prev_frame):
    while cap.isOpened():
        time1 = time.time_ns()
        _, frame = cap.read()
        frame = cv2.resize(frame,(640,480),interpolation = cv2.INTER_AREA)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        contours = find_contours(cap, output_video, prev_frame, gray)
        prev_frame = gray
        time2 = time.time_ns()
        show_data(time1, time2)

def main():
    a, b = initalize_source()
    c = initalize_video()
    main_loop(a, c, b)

if __name__ == "__main__":
    main()