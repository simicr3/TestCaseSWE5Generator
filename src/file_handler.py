import pandas as pd
import os
import shutil
import re
import logging
from datetime import datetime

class FileHandler:
    def __init__(self, template_path):
        self.template_path = template_path
        self.rte_pattern = re.compile(r"(Rte_(?:Read|Write|Call)(?:_[A-Za-z0-9]+)+)\s*\((.*)\)")
        
    def load_ports_data(self, excel_path):
        """Load ports data from Excel file"""
        try:
            df = pd.read_excel(excel_path)
            if 'Sender' not in df.columns or 'Receiver' not in df.columns:
                raise ValueError("Excel file must contain 'Sender' and 'Receiver' columns")
            return df
        except Exception as e:
            logging.error(f"Error loading ports data: {str(e)}")
            raise
            
    def load_test_case_names(self, csv_path):
        """Load test case names from CSV file"""
        try:
            df = pd.read_csv(csv_path, usecols=['ID', 'Name'])
            return df
        except Exception as e:
            logging.error(f"Error loading test case names: {str(e)}")
            raise
            
    def scan_source_files(self, source_path):
        """Scan source files for RTE calls"""
        results = []
        for root, _, files in os.walk(source_path):
            for file in files:
                if file.endswith(('.c', '.h')):
                    file_path = os.path.join(root, file)
                    self._scan_file(file_path, results)
        return results
        
    def _scan_file(self, file_path, results):
        """Scan a single file for RTE calls"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line_num, line in enumerate(f, 1):
                    if self._should_process_line(line):
                        for match in self.rte_pattern.finditer(line):
                            results.append({
                                'file': os.path.basename(file_path),
                                'path': file_path,
                                'line': line_num,
                                'function': match.group(1),
                                'arguments': self._extract_arguments(match.group(2))
                            })
        except Exception as e:
            logging.warning(f"Error scanning file {file_path}: {str(e)}")
            
    def _should_process_line(self, line):
        """Check if line should be processed"""
        stripped = line.lstrip()
        return not (stripped.startswith('//') or 
                   stripped.startswith('/*') or 
                   stripped.startswith('*') or 
                   stripped.startswith('#') or 
                   'FUNC(' in stripped)
                   
    def _extract_arguments(self, args_str):
        """Extract and clean variable names from function arguments"""
        args = args_str.split(',')
        clean_args = []
        for arg in args:
            # Remove type casts
            arg = re.sub(r'\([^)]*\)', '', arg)
            # Extract variable name
            match = re.search(r'[&*]?\s*([A-Za-z_][A-Za-z0-9_]*)\s*$', arg)
            if match:
                clean_args.append(match.group(1))
        return clean_args
        
    def create_test_case_file(self, template_path, output_path, test_case_info):
        """Create a test case file from template"""
        try:
            # Copy template file
            shutil.copy2(template_path, output_path)
            
            # Replace placeholders in the copied file
            with open(output_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Replace values
            replacements = {
                'Sender_Comment_Global': test_case_info['sender_function'],
                'Sender_Path_Global': test_case_info['sender_path'],
                'Sender_Var_Global': test_case_info['sender_variable'],
                'Receiver_Comment_Global': test_case_info['receiver_function'],
                'Receiver_Path_Global': test_case_info['receiver_path'],
                'Receiver_Var_Global': test_case_info['receiver_variable']
            }
            
            for key, value in replacements.items():
                content = content.replace(key, value)
                
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
                
        except Exception as e:
            logging.error(f"Error creating test case file: {str(e)}")
            raise