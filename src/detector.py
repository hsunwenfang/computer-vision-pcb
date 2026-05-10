
import cv2
import numpy as np


class Detector:

    def __init__(self, ksize=5, sigma=1.0):
        self.ksize = ksize
        self.sigma = sigma

    def detect(self, test_path, temp_path):
        test_img = cv2.imread(test_path, cv2.IMREAD_GRAYSCALE)
        temp_img = cv2.imread(temp_path, cv2.IMREAD_GRAYSCALE)
        diff = cv2.absdiff(test_img, temp_img)