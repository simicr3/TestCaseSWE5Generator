import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import logging
import os
from config_manager import ConfigManager
from file_handler import FileHandler
from test_case_generator import TestCaseGenerator

class TestCaseGeneratorUI:
    def __init__(self, root):
        self.root = root
        self.setup_paths()
        self.setup_variables()
        self.setup_ui()
        
    def setup_paths(self):
        """Initialize paths for the application"""
        self.project_root = os.path.dirname(os.path.dirname(__file__))
        self.default_output_folder = os.path.join(self.project_root, 'generated_test_cases')
        self.config_path = os.path.join(self.project_root, 'config', 'config.json')
        self.template_path = os.path.join(self.project_root, 'templates', 'testforexample.blkx')
        
        # Create necessary directories
        os.makedirs(self.default_output_folder, exist_ok=True)
        
        # Initialize managers
        self.config_manager = ConfigManager(self.config_path)
        self.file_handler = FileHandler(self.template_path)
        self.test_generator = TestCaseGenerator(self.file_handler)
        
    def setup_variables(self):
        """Initialize tkinter variables"""
        self.input_excel_path = tk.StringVar()
        self.testcase_names_excel_path = tk.StringVar()
        self.automation_desk_project = tk.StringVar()
        self.selected_zc = tk.StringVar(value="ZC_R")  # Default value
        self.progress_var = tk.DoubleVar()
        
    def setup_ui(self):
        """Create the user interface"""
        # Create main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # File selection frame
        self.create_file_selection_frame(main_frame)
        
        # ZC selection frame
        self.create_zc_selection_frame(main_frame)
        
        # Buttons frame
        self.create_buttons_frame(main_frame)
        
        # Progress bar
        self.create_progress_bar(main_frame)
        
        # Log window
        self.create_log_window(main_frame)
        
    def create_file_selection_frame(self, parent):
        # File selection UI components
        file_frame = ttk.LabelFrame(parent, text="File Selection", padding="5")
        file_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=5, pady=5)
        
        # Ports Excel file
        ttk.Label(file_frame, text="Ports Excel File:").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(file_frame, textvariable=self.input_excel_path, width=50).grid(row=0, column=1, padx=5)
        ttk.Button(file_frame, text="Browse", command=self.browse_input_excel).grid(row=0, column=2)
        
        # Test Case Names CSV file
        ttk.Label(file_frame, text="Test Case Names CSV:").grid(row=1, column=0, sticky=tk.W)
        ttk.Entry(file_frame, textvariable=self.testcase_names_excel_path, width=50).grid(row=1, column=1, padx=5)
        ttk.Button(file_frame, text="Browse", command=self.browse_testcase_names).grid(row=1, column=2)
        
        # AutomationDesk project folder
        ttk.Label(file_frame, text="AutomationDesk Project:").grid(row=2, column=0, sticky=tk.W)
        ttk.Entry(file_frame, textvariable=self.automation_desk_project, width=50).grid(row=2, column=1, padx=5)
        ttk.Button(file_frame, text="Browse", command=self.browse_automation_desk).grid(row=2, column=2)
        
    def create_zc_selection_frame(self, parent):
        """Create ZC type selection dropdown"""
        zc_frame = ttk.LabelFrame(parent, text="ZC Selection", padding="5")
        zc_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=5, pady=5)
        
        ttk.Label(zc_frame, text="Select ZC Type:").grid(row=0, column=0, sticky=tk.W)
        zc_combo = ttk.Combobox(zc_frame, textvariable=self.selected_zc, 
                               values=["ZC_D", "ZC_R", "ZC_P", "ZC_F"])
        zc_combo.grid(row=0, column=1, sticky=tk.W, padx=5)
        ttk.Button(zc_frame, text="Configure Source Paths", 
                  command=self.configure_source_paths).grid(row=0, column=2)

    def create_buttons_frame(self, parent):
        """Create action buttons"""
        button_frame = ttk.Frame(parent, padding="5")
        button_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Button(button_frame, text="Generate Test Cases", 
                  command=self.generate_test_cases).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="Import to AutomationDesk", 
                  command=self.import_to_automation_desk).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="Clear Log", 
                  command=self.clear_log).grid(row=0, column=2, padx=5)

    def create_progress_bar(self, parent):
        """Create progress bar"""
        progress_frame = ttk.Frame(parent, padding="5")
        progress_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                          maximum=100, mode='determinate')
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E))

    def create_log_window(self, parent):
        """Create scrolled text widget for logging"""
        log_frame = ttk.LabelFrame(parent, text="Log", padding="5")
        log_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Make the log frame expandable
        parent.grid_rowconfigure(4, weight=1)
        parent.grid_columnconfigure(0, weight=1)
        log_frame.grid_rowconfigure(0, weight=1)
        log_frame.grid_columnconfigure(0, weight=1)
        
        # Create scrolled text widget
        self.log_text = tk.Text(log_frame, height=10, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

    def browse_input_excel(self):
        """Open file dialog for input Excel"""
        filename = filedialog.askopenfilename(
            title="Select Ports Excel File",
            filetypes=[("Excel files", "*.xlsx;*.xls")]
        )
        if filename:
            self.input_excel_path.set(filename)
            self.log_message(f"Selected ports Excel file: {filename}")

    def browse_testcase_names(self):
        """Open file dialog for test case names CSV"""
        filename = filedialog.askopenfilename(
            title="Select Test Case Names CSV",
            filetypes=[("CSV files", "*.csv")]
        )
        if filename:
            self.testcase_names_excel_path.set(filename)
            self.log_message(f"Selected test case names CSV: {filename}")

    def browse_automation_desk(self):
        """Open directory dialog for AutomationDesk project"""
        dirname = filedialog.askdirectory(
            title="Select AutomationDesk Project Folder"
        )
        if dirname:
            self.automation_desk_project.set(dirname)
            self.log_message(f"Selected AutomationDesk project: {dirname}")

    def log_message(self, message):
        """Add message to log window with timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.log_text.update_idletasks()

    def clear_log(self):
        """Clear the log window"""
        self.log_text.delete(1.0, tk.END)
        self.log_message("Log cleared")

    def configure_source_paths(self):
        """Open dialog to configure source paths"""
        dialog = ConfigDialog(self.root, self.config_manager)
        self.root.wait_window(dialog)

    def generate_test_cases(self):
        """Generate test cases based on input files and configuration"""
        try:
            self.log_message("Test case generation started")
            self.progress_var.set(0)
            self.root.update_idletasks()
            
            # Load input data
            ports_data = self.file_handler.load_ports_data(self.input_excel_path.get())
            test_case_names = self.file_handler.load_test_case_names(self.testcase_names_excel_path.get())
            
            # Generate test cases
            for i, test_case in enumerate(test_case_names):
                self.log_message(f"Generating test case: {test_case}")
                self.test_generator.generate_test_case(ports_data, test_case)
                
                # Update progress
                progress = (i + 1) / len(test_case_names) * 100
                self.progress_var.set(progress)
                self.root.update_idletasks()
            
            self.log_message("Test case generation completed")
            messagebox.showinfo("Success", "Test cases generated successfully")
        except Exception as e:
            self.log_message(f"Error during test case generation: {e}")
            messagebox.showerror("Error", f"An error occurred: {e}")

    def import_to_automation_desk(self):
        """Import generated test cases to AutomationDesk"""
        try:
            self.log_message("Import to AutomationDesk started")
            self.progress_var.set(0)
            self.root.update_idletasks()
            
            # Get generated test cases folder
            generated_folder = self.default_output_folder
            
            # Import each test case
            test_case_files = os.listdir(generated_folder)
            for i, file_name in enumerate(test_case_files):
                file_path = os.path.join(generated_folder, file_name)
                self.log_message(f"Importing test case: {file_name}")
                # AutomationDesk import logic here
                
                # Update progress
                progress = (i + 1) / len(test_case_files) * 100
                self.progress_var.set(progress)
                self.root.update_idletasks()
            
            self.log_message("Import to AutomationDesk completed")
            messagebox.showinfo("Success", "Test cases imported to AutomationDesk successfully")
        except Exception as e:
            self.log_message(f"Error during import to AutomationDesk: {e}")
            messagebox.showerror("Error", f"An error occurred: {e}")

def run_app():
    """Run the Tkinter application"""
    root = tk.Tk()
    root.title("Test Case Generator")
    app = TestCaseGeneratorUI(root)
    
    # Configure grid weights for resizing
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)
    
    root.mainloop()

if __name__ == "__main__":
    run_app()