# imports
import pandas as pd
import customtkinter as ctk
#Program
def load_data():
    global df
    df = pd.read_csv("/home/mkasra/Downloads/data.csv")

#Pandas
def search_data():

    city = Entry_city.get()
    name = ENtry_Name.get()
    age = Entry_Age.get()

    if not city or not name or not age:
        show_result("Please fill all fields!")
        return

    try:
        age = int(age)
    except ValueError:
        show_result("Age must be a number!")
        return

    result = df[
        (df["city"] == city) &
        (df["name"] == name) &
        (df["age"] == age)
    ]

    show_result(result)

def show_result(data):

    Output.delete("1.0", "end")

    if isinstance(data, pd.DataFrame):

        if data.empty:
            Output.insert("end", "No matching records found!")
        else:
            Output.insert("end", data.to_string(index=False))

    else:
        Output.insert("end", str(data))
#UI
app = ctk.CTk()
app.title("My app")
app.geometry("500x500")


#Text
Text=ctk.CTkLabel(master=app,text="Search Your Data",text_color="#B7D0CC",font=("Tahoma", 30))
Text.grid(row=1,column=1)

#CityText
cityText=ctk.CTkLabel(master=app,text="City:",text_color="#3BB843",font=("Tahoma",25))
cityText.grid(row=3,column=1)
#NameText
NameText=ctk.CTkLabel(master=app,text="Name:",text_color="#3BB843",font=("Tahoma",25))
NameText.grid(row=5,column=1)
#AgeText
Agetext=ctk.CTkLabel(master=app,text="Age:",text_color="#3BB843",font=("Tahoma",25))
Agetext.grid(row=7,column=1)

#EntryCity
Entry_city=ctk.CTkEntry(master=app,height=20,width=200,font=("Tahoma",25))
Entry_city.grid(row=3, column=3)
#EntryName
ENtry_Name=ctk.CTkEntry(master=app,height=20,width=200,font=("Tahoma",25))
ENtry_Name.grid(row=5,column=3)
#EntryAge
Entry_Age=ctk.CTkEntry(master=app,height=20,width=200,font=("Tahoma",25))
Entry_Age.grid(row=7,column=3)

#Button
Button=ctk.CTkButton(master=app,command=search_data,text="Search",fg_color="#217DAE",font=("Tahoma",25))
Button.grid(row=8,column=1)

#TextBox
Output = ctk.CTkTextbox(
    master=app,
    width=250,
    height=250,
    font=("Tahoma", 16)
)
Output.grid(row=10, column=1)
load_data()
app.mainloop()
