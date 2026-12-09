from PIL import Image
import numpy as np
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox

class App:
    def __init__(self):
        self.path = ''
        self.window = tk.Tk()
        self.window.minsize(width=600, height=400)
        self.window.title('Most colors in a photo')
        self.text = ttk.Label(self.window, text="10 top colors in a photo")
        self.text.pack()
        self.file = ttk.Button(self.window, text="Pick Photo", command=self.file_path)
        self.file.pack()
        self.convert_btn = ttk.Button(self.window, text="Find colors", command=self.convert)
        self.convert_btn.pack()
        self.file_path_label = ttk.Label(self.window, text="File:")
        self.file_path_label.pack()
        self.unique_colors_label = ttk.Label(self.window, text="")
        self.unique_colors_label.pack()

        self.update_convert_btn()


    def file_path(self):

        path = filedialog.askopenfilename(
            defaultextension='.png',
            filetypes=[('PNG', '*.png'), ('JPG', '*.jpg'), ('All files', '*')],
            title='Pick a file')
        self.path = path

        if len(path) > 80:
            self.file_path_label.config(text=f"File: {path[80]}...")
        else:
            self.file_path_label.config(text=f"File: {path}")

        self.update_convert_btn()


    def convert(self):
        
        try:
            img = Image.open(self.path)
            img_arr = np.array(img)

            unique_colors_str = ""

            pixels_list = []

            for row in img_arr:
                for pixel in row:
                    pixels_list.append(pixel)

            unique_pixels, count_unique_pixels = np.unique(
                np.array(pixels_list),
                axis=0,
                return_counts=True
            )
        
            if len(unique_pixels) > 10:
                for i in range(0, 10):
                    unique_colors_str += f"{np.flip(unique_pixels, axis=0)[i]} : {round(((np.flip(count_unique_pixels, axis=0)[i]/count_unique_pixels.sum()) * 100), 5)} %\n"
            else:
                for i in range(0, len(unique_pixels)):
                    unique_colors_str += f"{np.flip(unique_pixels, axis=0)[i]} : {round(((np.flip(count_unique_pixels, axis=0)[i]/count_unique_pixels.sum()) * 100), 5)} %\n"

            self.unique_colors_label.config(text=unique_colors_str)
            self.path = ''
            self.update_convert_btn()

        except Exception as e:
            messagebox.showerror(title="Error", message=e)

    def update_convert_btn(self):
        if len(self.path) > 0:
            self.convert_btn.config(state='normal')
        else:
            self.convert_btn.config(state='disable')


if __name__ == "__main__":
    app = App()
    app.window.mainloop()

# [
#     [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
#     [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
#     [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
#     [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
# ]

