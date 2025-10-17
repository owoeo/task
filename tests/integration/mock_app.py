import tkinter as tk

class MockApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mock App")
        self.geometry("200x100")
        
        self.label_text = tk.StringVar()
        self.label_text.set("Not Clicked")
        
        self.label = tk.Label(self, textvariable=self.label_text)
        self.label.pack(pady=10)
        
        self.button = tk.Button(self, text="Click Me", command=self.on_click)
        self.button.pack(pady=10)

    def on_click(self):
        self.label_text.set("Clicked!")

if __name__ == "__main__":
    app = MockApp()
    app.mainloop()
