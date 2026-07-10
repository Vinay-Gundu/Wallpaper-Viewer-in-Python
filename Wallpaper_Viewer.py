#The best part is, if tomoroow we add more wallpapers to this for "Wallpaper" folder , it will work fine

from tkinter import *
from PIL import ImageTk , Image
import os                         # isse tum files and folders ke ander navigate kar sakte ho

def rotate_image():
    global counter
    img_label.config(image = img_array[counter%len(img_array)])  # For rotating the images ->counter%len(img_array) . This is the logic
    counter +=  1
counter =1

root = Tk()
root.title("Wallpaper Viewer")
root.geometry('400x500')
root.configure(background= "black")
files = os.listdir('Wallpapers')    # willl give all the file names in the wallpaper directory
# print(files)
img_array = []

for file in files :
    img = Image.open(os.path.join('Wallpapers' , file))   # mentioned the complete path adn individual file
    resized_img = img.resize((300,400))
    img_array.append(ImageTk.PhotoImage(resized_img))

#print(img_array)
# to display images
img_label = Label(root , image =img_array[0])
img_label.pack(pady = (15,10))

# For next button
nxt_button  = Button(root , text="Next", bg="white", fg="black", width=40 , height=2, command = rotate_image)
# command = rotatoe_image -> we have attaced a funtion to this buttion
nxt_button.pack()

root.mainloop()