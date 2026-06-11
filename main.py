from ast import main

import requests
# response = requests.get("https://jsonplaceholder.typicode.com/posts") # GET, POST, PUT, DELETE
# # print(response) # 200 - muvaffaqiyatli, 404 - topilmadi, 500 - server xatosi
# if response.status_code == 200:
#     print(response.json()) # json formatidagi javobni python formatiga o'tkazish
# else:    print("Xatolik yuz berdi:", response.status_code)

city_name = input("Shahar nomini kiriting: ")
api_key = "a86269e3c246e6eace437dafd321466c"
response = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric")
if response.status_code == 200:
    data = response.json()['main']['temp']
    print(f"{city_name} shahridagi harorat: {data}°C")
else:
    print("Xatolik yuz berdi:", response.status_code)