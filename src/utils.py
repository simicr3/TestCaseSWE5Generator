import sys
import traceback
import logging
from tkinter import messagebox
from datetime import datetime

def show_error():
    """Handle and display errors"""
    error_type, error_value, error_traceback = sys.exc_info()
    tb_str = ''.join(traceback.format_tb(error_traceback))
    error_message = f"An error occurred:\n{error_type.__name__}: {error_value}\n\nTraceback:\n{tb_str}"
    print(error_message)
    messagebox.showerror("Error", error_message)

def setup_logging():
    """Configure logging"""
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def format_timestamp():
    """Return formatted timestamp"""
    return datetime.now().strftime("%H:%M:%S")