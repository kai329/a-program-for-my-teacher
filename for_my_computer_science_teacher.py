import tkinter as tk
import hashlib
import time

def PrintWords():
    global words
    temp = []
    for i in words:
        print(chr(i), end="")
        temp.append(chr(i))
    return temp


class MY_GUI():
    def __init__(self, init_window_name):
        self.init_window_name = init_window_name
        self.set_init_window()

    # 设置窗口
    def set_init_window(self):
        # 基础窗口设置
        self.init_window_name.title("v1.2")
        self.init_window_name.geometry('700x500+100+100')  # 调整初始位置更合理
        self.init_window_name["bg"] = "white"
        self.init_window_name.attributes("-alpha", 1)

        # 注释掉隐藏边框的设置（否则无法关闭窗口），如需保留请添加关闭按钮
        # self.init_window_name.overrideredirect(True)

        # 禁止调整窗口大小
        self.init_window_name.resizable(False, False)

        # 获取要显示的文本
        display_text = ''.join(PrintWords())

        # 创建标签并设置位置和样式
        self.init_data_label = tk.Label(
            self.init_window_name,
            text=display_text,
            bg="white",
            font=("Arial", 14)  # 设置字体大小
        )
        self.init_data_label.pack(pady=50)  # 垂直间距50像素

        # 添加关闭按钮
        close_btn = tk.Button(
            self.init_window_name,
            text="关闭",
            command=self.init_window_name.quit,
            width=10,
            height=2
        )
        close_btn.pack(pady=20)

    # 获取当前时间
    def get_current_time(self):
        current_time = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(time.time()))
        return current_time


def gui_start():
    """启动GUI窗口"""
    init_window = tk.Tk()
    ZMJ_PORTAL = MY_GUI(init_window)
    init_window.mainloop()


words = [103, 111, 111, 100, 32, 108, 117, 99, 107, 44, 32, 97, 110, 100, 32, 119, 105, 115, 104, 32, 121, 111, 117, 32, 115, 117, 114, 118, 105, 118, 101, 32, 117, 110, 116, 105, 108, 32, 51, 48, 48, 48]
LOG_LINE_NUM = 0
if __name__ == "__main__":
    if 1 + 1 == 3:
        print("apocalypse is coming")
    else:
        gui_start()