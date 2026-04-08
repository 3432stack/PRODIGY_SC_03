import customtkinter as ct 
import string

window = ct.CTk()
window.title("Password complexity checker")

ct.set_appearance_mode("Dark")
ct.set_default_color_theme("blue")

first_frame = ct.CTkFrame(master=window, width=700, height=400,fg_color= "white", )
first_frame.place(relx = 0.27, rely = 0.2)

text_label = ct.CTkLabel(master= first_frame, text="PASSWORD COMPLEXITY CHECKER",text_color="black",font=("Arial", 17), )
text_label.place(relx = 0.28, rely = 0.1)

pass_entry = ct.CTkEntry(master=first_frame, placeholder_text= "Enter your password",fg_color= "white",width= 260, text_color= "black")
pass_entry.place(relx = 0.3, rely = 0.7)

password = ct.CTkLabel(master = first_frame, text="Password", text_color= "black",font=("Arial", 17) ) 
password.place(relx = 0.44, rely = 0.6)

percent = []
text_screen = ""


result_text = ct.CTkLabel(master=first_frame, text= " ", text_color="red", font=("Ariel", 17) )
result_text.place(relx = 0.35, rely = 0.4)

result_percent = ct.CTkLabel(master=first_frame, text = "", font= ("arial", 35), text_color="red")
result_percent.place(relx = 0.45, rely = 0.3) 


def number_check():
    
    try:
        global text_screen
        global percent 
        percent = []
        user_input = pass_entry.get()
        new_list = list(user_input)
        new_list_size = len(new_list)

        upper_list = string.ascii_uppercase
        lower_list = string.ascii_lowercase
        char_list = string.punctuation
        number_list = string.digits


        '''result_text = ct.CTkLabel(master=first_frame, text= " ", text_color="red", font=("Ariel", 17) )
        result_text.place(relx = 0.35, rely = 0.4)

        result_percent = ct.CTkLabel(master=first_frame, text = "", font= ("arial", 35), text_color="red")
        result_percent.place(relx = 0.45, rely = 0.3) '''

       
        if new_list_size == 8 :
            percent.append(5)
            for i in new_list:
                if i in upper_list:
                    percent.append(20)
                    break
                else: 
                    continue
                    
            for s in new_list:
                if s in lower_list:
                    percent.append(20)
                    break
                else:
                    continue       

            for j in new_list:
                if j in char_list:
                    percent.append(20)
                    break 
                else:
                    continue

            for k in new_list:
                if k in number_list:
                    percent.append(20)
                    break
                else:
                    continue
                        
        elif new_list_size > 8 and new_list_size <= 12:
            percent.append(10)
            
            for i in new_list:
                if i in upper_list:
                    percent.append(20)
                    break
                else: 
                    continue
                    
            for s in new_list:
                if s in lower_list:
                    percent.append(20)
                    break
                else:
                    continue       

            for j in new_list:
                if j in char_list:
                    percent.append(20)
                    break 
                else:
                    continue

            for k in new_list:
                if k in number_list:
                    percent.append(20)
                    break
                else:
                    continue
        
        elif new_list_size > 12 and new_list_size <= 16:
            percent.append(15)
            for i in new_list:
                if i in upper_list:
                    percent.append(20)
                    break
                else: 
                    continue
                    
            for s in new_list:
                if s in lower_list:
                    percent.append(20)
                    break
                else:
                    continue       

            for j in new_list:
                if j in char_list:
                    percent.append(20)
                    break 
                else:
                    continue

            for k in new_list:
                if k in number_list:
                    percent.append(20)
                    break
                else:
                    continue
            
        elif new_list_size > 16:
            percent.append(20)

            for i in new_list:
                if i in upper_list:
                    percent.append(20)
                    break
                else: 
                    continue
                    
            for s in new_list:
                if s in lower_list:
                    percent.append(20)
                    break
                else:
                    continue       

            for j in new_list:
                if j in char_list:
                    percent.append(20)
                    break 
                else:
                    continue

            for k in new_list:
                if k in number_list:
                    percent.append(20)
                    break
                else:
                    continue

        else:
            text_screen  = "password must be of 8 character"
            result_text.configure(text = text_screen,)
            

            result_percent.configure(text ="??")
            
            
    except:
        text_screen = "please enter password first"
        result_text.configure(text = text_screen, text_color = "Red" )
        
            
    total_percent = sum(percent)
     
    if total_percent <= 30 and total_percent > 0:

        text_screen = "Very weak – easy to guess"
        result_text.configure(text = text_screen, text_color = "red")
        
        
        result_percent.configure(text = f"{total_percent}%", text_color = "red" )
        
    

    elif total_percent > 30 and total_percent <= 60:

        text_screen = "Moderate – could be stronger"
        result_text.configure(text = text_screen, text_color = "red")
        

        result_percent.configure(text = f"{total_percent}%", text_color = "red")
        


    elif total_percent > 60 and total_percent <= 80:
    
        text_screen = "Almost strong, just a bit more complexity"
        result_text.configure(text = text_screen, text_color = "orange")
        

        result_percent.configure(text = f"{total_percent}%",text_color = "orange")
        

    elif total_percent > 80 and total_percent <= 100:
       
        text_screen = "Hard to guess and well balanced"
        result_text.configure(text = text_screen, text_color = "green")
        

        result_percent.configure(text = f"{total_percent}%", text_color = "green" )
        

check_button = ct.CTkButton(master=first_frame, text="Check", command= number_check)
check_button.place(relx = 0.40, rely = 0.8)

window.mainloop()

