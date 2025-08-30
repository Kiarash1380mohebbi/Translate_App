from customtkinter import *
import customtkinter as ctk 
from translate import Translator

win = CTk()
set_appearance_mode("light")
set_default_color_theme("blue")
win.geometry("1000x500")
win.title('Translate')
win.resizable(False, False)
win.attributes(alpha=0.95)

#تبدیل فارسی به انگلیسی
translator = Translator(to_lang='en', from_lang='fa')

def fa_to_en(textbox1, textbox2):
    global translator
    text_fa = textbox2.get("1.0", "end").strip() 
    if text_fa:
        translations = translator.translate(text_fa)
        textbox1.delete("1.0", "end") 
        textbox1.insert("end", translations)

def Delete(textbox1, textbox2):
    textbox1.delete("1.0", "end")
    textbox2.delete("1.0", "end")

from_app = ctk.CTkFrame(win, width=950, height=450, fg_color="#76BAD3")
from_app.pack(padx=10, pady=10)

textbox_frame = CTkFrame(from_app, fg_color="transparent")
textbox_frame.pack(pady=20, padx=10, fill="both", expand=True)

left_frame = CTkFrame(textbox_frame, fg_color="transparent")
left_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

textbox1 = CTkTextbox(left_frame, width=450, height=300,wrap='word')
textbox1.pack(fill="both", expand=True)

label1 = CTkLabel(left_frame, text="English", font=("Arial", 14, "bold"))
label1.pack(pady=(10, 0))

right_frame = CTkFrame(textbox_frame, fg_color="transparent")
right_frame.pack(side="right", fill="both", expand=True, padx=(5, 0))

textbox2 = CTkTextbox(right_frame, width=450, height=300,wrap='word')
textbox2.pack(fill="both", expand=True)

label2 = CTkLabel(right_frame, text="فارسی", font=("Arial", 14, "bold"))
label2.pack(pady=(10, 0))

btn_frame = CTkFrame(win, width=400, height=180, corner_radius=10)
btn_frame.pack(padx=10, pady=5)

btn_translate = CTkButton(btn_frame, width=140, height=30, corner_radius=15, 
                         text='Translate', fg_color="#4CC5DA", text_color="#000000",
                         command=lambda: fa_to_en(textbox1, textbox2))
btn_translate.pack(padx=10, pady=5)

btn_delete = CTkButton(btn_frame, width=140, height=30, corner_radius=15,
                      text='Delete', fg_color="#4CC5DA", text_color="#000000",
                      command=lambda: Delete(textbox1, textbox2))
btn_delete.pack(padx=10, pady=5)  

win.mainloop()