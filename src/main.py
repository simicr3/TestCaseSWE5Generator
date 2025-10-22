import tkinter as tk
from utils import setup_logging
from ui_manager import TestCaseGeneratorUI

def main():
    try:
        print("Starting application...")
        setup_logging()
        
        root = tk.Tk()
        root.title("SWE5 Test Case Generator")
        root.minsize(800, 600)
        
        print("Creating application...")
        app = TestCaseGeneratorUI(root)
        print("Application created, starting main loop...")
        
        # Center the window
        window_width = 1000
        window_height = 800
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        center_x = int(screen_width/2 - window_width/2)
        center_y = int(screen_height/2 - window_height/2)
        root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
        
        root.mainloop()
        
    except Exception as e:
        print(f"Error starting application: {str(e)}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    print("Script starting...")
    main()