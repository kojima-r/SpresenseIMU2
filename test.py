#!/usr/bin/env python3


# https://matplotlib.org/gallery/user_interfaces/embedding_in_tk_sgskip.html
# https://matplotlib.org/gallery/animation/simple_anim.html
# https://qiita.com/nv-h/items/92feeb34338c09c6d2a2

import serial

import tkinter
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg, NavigationToolbar2Tk)
from matplotlib.figure import Figure
import matplotlib.animation as animation

import numpy as np
from collections import deque
import struct


def _quit():
    root.quit()     # stops mainloop
    root.destroy()  # this is necessary on Windows to prevent
                    # Fatal Python Error: PyEval_RestoreThread: NULL tstate
    readSerial.close()
def init():  # only required for blitting to give a clean slate.
    line.set_ydata(np.sin(x))
    return line,

import binascii
def hex2float(s):
    #byte_data = bytes.fromhex(s)
    #float_value = struct.unpack('<f', byte_data)[0]
    return struct.unpack('>f', binascii.unhexlify(s))[0]
def hex2int(s):
    return int("0x"+s,16)
data=[]
lines=""
first_pos=None
def _reset():
    global first_pos
    first_pos=None
def animate(i):
    global data
    global lines
    global line
    global first_pos
    lines_b = readSerial.read_all() # 1 line (upto '\n')
    if len(lines_b)>0:
        lines+=lines_b.decode('utf-8')
    index = lines.find('\n')
    if index>=0:
        target_line=lines[:index+1]
        lines=lines[index+1:]
        for l in target_line.split("\n")[:-1]:
            arr=l.split(",")
            print(l)
            if len(arr)>=18 and len(arr[0])>0:
                count=hex2int(arr[0].strip())
                thermo=hex2float(arr[1].strip())
                gx=hex2float(arr[2].strip())
                gy=hex2float(arr[3].strip())
                gz=hex2float(arr[4].strip())
                ax=hex2float(arr[5].strip())
                ay=hex2float(arr[6].strip())
                az=hex2float(arr[7].strip())
                qw=hex2float(arr[8].strip())
                qx=hex2float(arr[9].strip())
                qy=hex2float(arr[10].strip())
                qz=hex2float(arr[11].strip())
                vx=hex2float(arr[12].strip())
                vy=hex2float(arr[13].strip())
                vz=hex2float(arr[14].strip())
                px=hex2float(arr[15].strip())
                py=hex2float(arr[16].strip())
                pz=hex2float(arr[17].strip())
                stop_flag=0
                if len(arr)>18:
                    stop_flag=hex2int(arr[18].strip())
                if first_pos is None:
                    first_pos=[px,py,pz]
                px-=first_pos[0]
                py-=first_pos[1]
                pz-=first_pos[2]
                print("{:2.3f},{:2.3f},{:2.3f}".format(vx,vy,vz))
                print("{:2.3f},{:2.3f},{:2.3f}".format(px,py,pz))
                e=(count, qw, qx, qy, qz, vx, vy, vz, px, py, pz, ax, ay, az, gx, gy, gz, thermo, stop_flag)
                #print(e)
                data.append(e)
    #print("====")
    if(len(data)>100):
        data=data[-100:]
    xs=[0.0]*100
    ys=[0.0]*100
    if len(data)>3:
        xs=[]
        ys=[]
        for e in data:
            xs.append(e[8])
            ys.append(e[9])
        #
        line.set_xdata(xs)  # update the data.
        line.set_ydata(ys)  # update the data.
    return line,


readSerial = serial.Serial('/dev/ttyUSB0',115200, timeout=3)
root = tkinter.Tk()
root.wm_title("Embedding in Tk anim")

fig = Figure()
# FuncAnimationより前に呼ぶ必要がある
canvas = FigureCanvasTkAgg(fig, master=root)  # A tk.DrawingArea.

x = np.arange(0, 3, 0.01)  # x軸(固定の値)
l = np.arange(0, 8, 0.01)  # 表示期間(FuncAnimationで指定する関数の引数になる)
plt = fig.add_subplot(111)
#plt.set_xlim([0.0, 1000.0])
plt.set_xlim([-1.0, 1.0])
plt.set_ylim([-1.0, 1.0])
#plt.set_ylim([0.0, 3.0])

line, = plt.plot(x, np.sin(x))

ani = animation.FuncAnimation(fig, animate, l,
    init_func=init, interval=10, blit=True,
    )

toolbar = NavigationToolbar2Tk(canvas, root)
canvas.get_tk_widget().pack()

buttonReset = tkinter.Button(master=root, text="Reset", command=_reset)
buttonReset.pack()
button = tkinter.Button(master=root, text="Quit", command=_quit)
button.pack()

tkinter.mainloop()

