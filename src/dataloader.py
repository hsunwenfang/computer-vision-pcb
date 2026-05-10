
import os, sys
from collections import defaultdict

import pandas as pd


class DataLoader:

    def __init__(self):
        self.data_rpath = '/Users/hsunwenfang/Documents/computer-vision-pcb/data/DeepPCB-master/PCBData/'
        self.csv_path = os.path.join(self.data_rpath, 'data.csv')
        pass

    def to_csv(self):
        dic = {'group': [], 'testimgpath': [],'tempimgpath': [], 'txtpath':[]}
        for gdir in os.scandir(self.data_rpath):
            if not gdir.is_dir():
                continue
            gdir = gdir.name
            numdir = gdir.split('group')[-1]
            print(type(gdir), gdir, numdir)
            imgdir, txtdir = os.path.join(gdir, numdir), os.path.join(gdir, numdir+'_not')
            txts = os.listdir(os.path.join(self.data_rpath, txtdir))
            tempimgs, testimgs = [t[:-4]+'_temp.jpg' for t in txts], [t[:-4]+'_test.jpg' for t in txts]
            # print(imgs_temp, imgs_test)
            dic['group'] += len(txts)*[gdir]
            dic['txtpath'] += [os.path.join(txtdir, txt) for txt in txts]
            dic['testimgpath'] += [os.path.join(imgdir, testimg) for testimg in testimgs]
            dic['tempimgpath'] += [os.path.join(imgdir, tempimg) for tempimg in tempimgs]
        pd.DataFrame(dic).to_csv(self.csv_path, index=False)
    
    def from_csv(self):
        pass

def test_dataloader():
    dataloader = DataLoader()
    dataloader.to_csv()

if __name__ == "__main__":
    test_dataloader()