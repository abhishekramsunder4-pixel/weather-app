import requests
import tkinter as tk 
import os 
from dotenv import load_dotenv
from PIL import Image, ImageTk, ImageOps
load_dotenv()
BASE_DIR = os.path.dirname(__file__)
def weather_prediction():
    try:
    
        api_key = os.getenv("my_api_key")

        if not api_key:
            print("Error:Api key not found.\n")
            return
        
        city = search_bar.get()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        get_request = requests.get(url)

        data= get_request.json() 
          
        weather_data = data["weather"][0]["main"]

        filename = weahter_list.get(weather_data,"base_theme.png")
        new_image = Image.open(os.path.join(BASE_DIR, filename)).resize((400,500))
        new_photo = ImageTk.PhotoImage(new_image)
        canvas.image = new_photo
        new_bg_photo = canvas.itemconfig(bg_image_on_canavas,image = new_photo)

        temperature = data["main"]["temp"]
        humid = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        canvas.itemconfig(result_text,text = f"""
        The Temperature is {temperature}°c
        The Humidity is {humid}%
        The Weather is {weather.title()}. """,fill = "white")
    except KeyError:
        print("Invalid city name.")
        canvas.itemconfig(result_text,text = f"city not found .",fill ="white")

weahter_list = {
    "Clear" : "clear.jpg",
    "Clouds" : "cloudy_sky.jpg",
    "Rain"  : "Rainy.png",
    "Thunderstorm" : "Thunder_storm.png",
    "Snow" : "snow.jpg"
}


root = tk.Tk()

root.title("Weather app")
root.geometry("400x500")


bg_image = Image.open(os.path.join(BASE_DIR, "base_theme.png")).resize((400,500))
bg_photo = ImageTk.PhotoImage(bg_image)
img_width,img_height = bg_image.size

canvas = tk.Canvas(root,width = img_width,height = img_height,highlightthickness=0,bd = 0 )
canvas.pack(fill = "both",expand = True)

bg_image_on_canavas = canvas.create_image(0,0,image = bg_photo,anchor = "nw")

result_text = canvas.create_text(img_width // 2, 250, text="", fill="white", font=("Arial", 15, "bold"))

heading = canvas.create_text(img_width//2,30,text = "Weather App",font = ("Times New Roman",20,"bold"),anchor = "n",fill = "white")

search_bar = tk.Entry(canvas,font = ("Arial",15))
search_button = tk.Button(canvas,text = "search",command = weather_prediction)

canvas.create_window(150,100,window = search_bar,width = 200,height = 30)
canvas.create_window(300,100,window = search_button,width = 60,height = 30)
root.bind('<Return>',lambda event: weather_prediction())
root.resizable(False,False)
root.mainloop()
