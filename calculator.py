import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Variable to store the expression
        self.expression = ""
        
        # Create display
        self.display_var = tk.StringVar()
        self.create_display()
        
        # Create buttons
        self.create_buttons()
    
    def create_display(self):
        """Create the display screen"""
        display_font = font.Font(size=20, weight="bold")
        display = tk.Entry(
            self.root,
            textvar=self.display_var,
            font=display_font,
            borderwidth=2,
            relief="solid",
            justify="right",
            state="readonly"
        )
        display.pack(fill="both", padx=10, pady=10, ipady=20)
    
    def create_buttons(self):
        """Create calculator buttons"""
        button_font = font.Font(size=16, weight="bold")
        
        # Button layout
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["C", "←"]
        ]
        
        button_frame = tk.Frame(self.root)
        button_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        for row in buttons:
            row_frame = tk.Frame(button_frame)
            row_frame.pack(fill="both", expand=True, pady=5)
            
            for btn_text in row:
                btn = tk.Button(
                    row_frame,
                    text=btn_text,
                    font=button_font,
                    command=lambda text=btn_text: self.on_button_click(text)
                )
                btn.pack(side="left", fill="both", expand=True, padx=5)
                
                # Color coding
                if btn_text in ["+", "-", "*", "/"]:
                    btn.config(bg="#FF9500", fg="white")
                elif btn_text == "=":
                    btn.config(bg="#4CAF50", fg="white")
                elif btn_text == "C":
                    btn.config(bg="#F44336", fg="white")
                elif btn_text == "←":
                    btn.config(bg="#FF5722", fg="white")
                else:
                    btn.config(bg="#E0E0E0")
    
    def on_button_click(self, char):
        """Handle button clicks"""
        if char == "C":
            # Clear
            self.expression = ""
        elif char == "←":
            # Backspace
            self.expression = self.expression[:-1]
        elif char == "=":
            # Calculate
            try:
                result = eval(self.expression)
                self.expression = str(result)
            except:
                self.expression = "Error"
        else:
            # Add character
            self.expression += char
        
        self.display_var.set(self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()
