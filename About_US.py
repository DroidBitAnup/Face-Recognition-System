import tkinter as tk
from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
import textwrap

ABOUT_TEXT = """
We are a team of passionate developers dedicated to building smart and reliable technology solutions. Our project — the Face Recognition Attendance System — is designed to simplify and automate the process of marking attendance using advanced facial recognition technology.

Our goal is to reduce manual work, eliminate errors, and provide a seamless attendance experience for institutions and organizations. By combining the power of artificial intelligence with modern web technologies, we aim to create a secure, efficient, and user-friendly system.

Behind this innovation is a team of developers who believe in learning through building. Every line of code reflects our commitment to accuracy, creativity, and continuous improvement.

We’re not just building software — we’re building smarter ways to connect people and technology.
"""

class AboutApp:
    def __init__(self,root):
        self.root=root
        self.root.geometry("900x600+400+90")
        self.root.title("About Us")
        
        self.root.minsize(900, 550)
        #self.root.resizable(False,False)



        #Icon
        icon=PhotoImage(file=r"Images\icon.png")
        root.iconphoto(False,icon)

        root.configure(bg="#70126a")

        
        # Header banner    
        header = Frame(self.root, bg="#0a4275", height=100)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)

        home=Button(header,text="Back",command=self.backHome,width=17,font=("times new roman", 30, "bold"),bg="#5decac",fg="black")
        home.place(x=770,y=15,width=120,height=50)

        Text1=Label(header, text="Face Recognition Attendance System",
                 bg="#0a4275", fg="white", font=("Times New Roman", 22, "bold"))
        Text1.pack(pady=(18, 2))
        Text2=Label(header, text="Smart • Secure • Seamless Attendance Automation",
                 bg="#0a4275", fg="#cfe2ff", font=("Times New Roman", 12, "italic"))
        Text2.pack()

        # Main content frame
        content = Frame(self.root, bg="#68cf9f", padx=20, pady=20)
        content.pack(fill="both", expand=True)

        # About Us Card
        card = Frame(content, bg="white", relief="groove", bd=2)
        card.pack(fill="both", expand=True, padx=40, pady=30)

        Aboutus=Label(card, text="About Us", bg="white", fg="#0a4275",
                 font=("Times New Roman", 18, "bold"))
        Aboutus.pack(anchor="nw", padx=20, pady=(15, 5))

        Text_Frame=Frame(card, bg="#0a4275", height=2)
        Text_Frame.pack(fill="x", padx=20, pady=(0, 15))

        about_text =Text(card, wrap="word", height=12, bg="white", fg="#1e1e1e",
                             font=("Times New Roman", 15), relief="flat")
        about_text.pack(fill="both", expand=True, padx=30, pady=(0, 10))
        about_text.insert("1.0", textwrap.fill(ABOUT_TEXT.strip(), width=85))
        about_text.configure(state="disabled")

        # Footer
        footer = Frame(self.root, bg="#0a4275", height=40)
        footer.pack(fill="x", side="bottom")
        footerText=Label(footer, text="Developed by DroidBit",
                 bg="#0a4275", fg="white", font=("Times New Roman", 10))
        footerText.pack(pady=10)


    def backHome(self):
        self.root.destroy()    


if __name__ == "__main__":
    root=Tk()
    obj = AboutApp(root)
    root.mainloop()
