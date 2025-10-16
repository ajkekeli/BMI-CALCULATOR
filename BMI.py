import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageDraw # Added ImageDraw for rounded corners

# --- Utility Function for Rounded Image (Optional but nice for professionalism) ---
def create_rounded_image(path, size):
    img = Image.open(path).resize(size)
    mask = Image.new('L', size, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0) + size, fill=255)
    img.putalpha(mask)
    return ImageTk.PhotoImage(img)

class BMIApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BMI CALCULATOR")
        self.geometry("420x620")
        self.resizable(False, False)
        self.configure(bg="#f6e8d7")
        # NOTE: Icon photo assumes 'LO.png' is available
        try:
            self.iconphoto(False, tk.PhotoImage(file="LO.png"))
        except:
             # Fallback if LO.png is not found
            pass

        # Shared variables
        self.gender = tk.StringVar(value="male")
        # Initialize variables to an empty string to catch conversion errors easily
        self.height = tk.StringVar(value="")
        self.weight = tk.StringVar(value="")
        self.age = tk.StringVar(value="")
        self.bmi_value = tk.DoubleVar()

        # Container for all pages
        container = tk.Frame(self, bg="#f6e8d7")
        container.pack(fill="both", expand=True)

        self.frames = {}
        for Page in (StartPage, InputPage, ResultPage):
            frame = Page(container, self)
            self.frames[Page] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(StartPage)


    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()


class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f6e8d7")

        # Professional logo with rounded corners
        try:
            # Attempt to use the rounded image utility
            self.logo_img = create_rounded_image("LO.jpg", (150, 150))
        except:
            # Fallback for logo if file is missing or PIL is not fully functional
            logo = Image.new('RGB', (150, 150), color = "#edd4c7")
            self.logo_img = ImageTk.PhotoImage(logo)

        tk.Label(self, image=self.logo_img, bg="#F1CEA3").pack(pady=30)

        tk.Label(
            self,
            text="BMI CALCULATOR",
            font=("Poppins", 20, "bold"),
            bg="#e0ccb9",
            fg="#100c0a",
        ).pack(pady=10)

        # Style for the Start button
        s = ttk.Style()
        s.configure('TButton', font=('Poppins', 12, 'bold'), borderwidth='4', relief='raised', foreground='black', background="#3cf4b7")
        s.map('TButton', background=[('active', "#34e62e")])

        ttk.Button(
            self,
            text="Start",
            
            command=lambda: controller.show_frame(InputPage)
        ).pack(pady=30, ipadx=20, ipady=5)


class InputPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f6e8d7")

        tk.Label(
            self,
            text="Enter Your Details",
            font=("Poppins", 16, "bold"),
            bg="#f6e8d7",
            fg="#f47c3c"
        ).pack(pady=10)

        # Gender images
        frame_gender = tk.Frame(self, bg="#f6e8d7")
        frame_gender.pack(pady=10)

        try:
            man_img = Image.open("man.jpg").resize((80, 80))
            self.man_photo = ImageTk.PhotoImage(man_img)
            woman_img = Image.open("woman.jpg").resize((80, 80))
            self.woman_photo = ImageTk.PhotoImage(woman_img)
        except:
            # Fallback if gender images are missing
            self.man_photo = tk.PhotoImage()
            self.woman_photo = tk.PhotoImage()


        tk.Radiobutton(
            frame_gender, image=self.man_photo, variable=controller.gender,
            value="male", bg="#f6e8d7", indicatoron=0, borderwidth=2, relief="ridge"
        ).grid(row=0, column=0, padx=20)

        tk.Radiobutton(
            frame_gender, image=self.woman_photo, variable=controller.gender,
            value="female", bg="#f6e8d7", indicatoron=0, borderwidth=2, relief="ridge"
        ).grid(row=0, column=1, padx=20)

        # Height
        tk.Label(self, text="Height (cm)", font=("Poppins", 12), bg="#f6e8d7").pack()
        tk.Entry(self, textvariable=controller.height, font=("Poppins", 12), width=10).pack(pady=5)

        # Weight
        tk.Label(self, text="Weight (kg)", font=("Poppins", 12), bg="#f6e8d7").pack()
        tk.Entry(self, textvariable=controller.weight, font=("Poppins", 12), width=10).pack(pady=5)

        # Age
        tk.Label(self, text="Age", font=("Poppins", 12), bg="#f6e8d7").pack()
        tk.Entry(self, textvariable=controller.age, font=("Poppins", 12), width=10).pack(pady=5)

        # --- New Error Label for Validation Feedback ---
        self.error_label = tk.Label(
            self, text="", font=("Poppins", 10), bg="#f6e8d7", fg="#ff3333"
        )
        self.error_label.pack(pady=10)
        # ---------------------------------------------

        btn_frame = tk.Frame(self, bg="#f6e8d7")
        btn_frame.pack(pady=20)

        tk.Button(
            btn_frame, text="Back", font=("Poppins", 12, "bold"),
            bg="#ccc", fg="black", relief="flat",
            command=lambda: controller.show_frame(StartPage), width=10
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            btn_frame, text="Calculate", font=("Poppins", 12, "bold"),
            bg="#f47c3c", fg="white", relief="flat",
            command=self.calculate_bmi, width=10
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            self, text="Clear", font=("Poppins", 10),
            bg="white", fg="#f47c3c", relief="flat",
            command=self.clear_inputs
        ).pack()

        self.controller = controller

    def clear_inputs(self):
        self.controller.height.set("")
        self.controller.weight.set("")
        self.controller.age.set("")
        self.error_label.config(text="") # Clear error message

    def calculate_bmi(self):
        # Reset error message
        self.error_label.config(text="")
        
        try:
            # Attempt to convert input strings to floats
            # This is where the ValueError will be raised if the input is not numeric
            w = float(self.controller.weight.get())
            h_cm = float(self.controller.height.get())

            if h_cm <= 0 or w <= 0:
                self.error_label.config(text="Height and Weight must be positive numbers.")
                return

            h_m = h_cm / 100 # Convert cm to meters
            bmi = round(w / (h_m ** 2), 1)
            self.controller.bmi_value.set(bmi)
            
            # Successfully calculated, proceed to result page
            result_page = self.controller.frames[ResultPage]
            result_page.update_result()
            self.controller.show_frame(ResultPage)
            
        except ValueError:
            # Handle the case where float() conversion fails (non-numeric input)
            self.error_label.config(text="Please enter valid numbers for Height and Weight.")
        except Exception as e:
            # Handle other potential errors (like missing age if that were required)
            print("General Calculation Error:", e)
            self.error_label.config(text="An unexpected error occurred during calculation.")


class ResultPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f6e8d7")

        tk.Label(
            self, text="Your BMI Result",
            font=("Poppins", 18, "bold"),
            bg="#f6e8d7", fg="#f47c3c"
        ).pack(pady=10)

        # Gauge image
        try:
            gauge = Image.open("gauge.jpg").resize((200, 150))
            self.gauge_img = ImageTk.PhotoImage(gauge)
        except:
             # Fallback if gauge image is missing
            gauge = Image.new('RGB', (200, 150), color = '#ccc')
            self.gauge_img = ImageTk.PhotoImage(gauge)

        tk.Label(self, image=self.gauge_img, bg="#f6e8d7").pack(pady=10)

        self.result_label = tk.Label(
            self, text="", font=("Poppins", 16, "bold"), bg="#f6e8d7", fg="black"
        )
        self.result_label.pack(pady=10)

        self.bmi_label = tk.Label(
            self, text="", font=("Poppins", 14), bg="#f6e8d7"
        )
        self.bmi_label.pack(pady=5)

        tk.Button(
            self, text="Recalculate", font=("Poppins", 12, "bold"),
            bg="#f47c3c", fg="white", relief="flat",
            command=lambda: controller.show_frame(InputPage)
        ).pack(pady=20)
        self.controller = controller

    def update_result(self):
        bmi = self.controller.bmi_value.get()
        if bmi < 18.5:
            status = "Underweight"
            color = "#00bfff"
        elif 18.5 <= bmi < 24.9:
            status = "Normal"
            color = "#00cc66"
        elif 25 <= bmi < 29.9:
            status = "Overweight"
            color = "#ffa500"
        else:
            status = "Obese"
            color = "#ff3333"

        self.result_label.config(text=status, fg=color)
        self.bmi_label.config(text=f"Your BMI is: {bmi}", fg=color)


if __name__ == "__main__":
    app = BMIApp()
    app.mainloop()