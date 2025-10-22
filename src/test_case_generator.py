import os
import logging
from datetime import datetime

class TestCaseGenerator:
    def __init__(self, file_handler):
        self.file_handler = file_handler
        
    def generate_test_case(self, ports_data, test_case_data, output_folder):
        """Generate a test case based on ports and test case data"""
        try:
            # Extract test case information
            test_id = test_case_data['ID']
            test_name = test_case_data['Name']
            
            # Find sender and receiver information
            sender_info = self._find_sender_info(ports_data)
            receiver_info = self._find_receiver_info(ports_data)
            
            if not sender_info or not receiver_info:
                raise ValueError("Could not find sender or receiver information")
                
            # Create test case info dictionary
            test_case_info = {
                'sender_function': sender_info['function'],
                'sender_path': sender_info['path'],
                'sender_variable': sender_info['arguments'][0],
                'receiver_function': receiver_info['function'],
                'receiver_path': receiver_info['path'],
                'receiver_variable': receiver_info['arguments'][0]
            }
            
            # Generate output filename
            filename = f"_{test_id}_{test_name}.blkx"
            output_path = os.path.join(output_folder, filename)
            
            # Create test case file
            self.file_handler.create_test_case_file(
                self.file_handler.template_path,
                output_path,
                test_case_info
            )
            
            return output_path
            
        except Exception as e:
            logging.error(f"Error generating test case: {str(e)}")
            raise
            
    def _find_sender_info(self, ports_data):
        """Find sender information in ports data"""
        try:
            if 'Sender' not in ports_data:
                raise ValueError("No Sender column found in ports data")
                
            sender = ports_data['Sender']
            sender_results = []
            
            # Scan for RTE Write calls
            source_files = self.file_handler.scan_source_files(self.source_path)
            for result in source_files:
                if (result['function'].startswith('Rte_Write_') and 
                    sender in result['function']):
                    sender_results.append(result)
                    
            if not sender_results:
                logging.warning(f"No RTE Write calls found for sender: {sender}")
                return None
                
            # Use the first found instance
            sender_info = sender_results[0]
            logging.info(f"Found sender info: {sender_info}")
            return sender_info
            
        except Exception as e:
            logging.error(f"Error finding sender info: {str(e)}")
            return None
            
    def _find_receiver_info(self, ports_data):
        """Find receiver information in ports data"""
        try:
            if 'Receiver' not in ports_data:
                raise ValueError("No Receiver column found in ports data")
                
            receiver = ports_data['Receiver']
            receiver_results = []
            
            # Scan for RTE Read calls
            source_files = self.file_handler.scan_source_files(self.source_path)
            for result in source_files:
                if (result['function'].startswith('Rte_Read_') and 
                    receiver in result['function']):
                    receiver_results.append(result)
                    
            if not receiver_results:
                logging.warning(f"No RTE Read calls found for receiver: {receiver}")
                return None
                
            # Use the first found instance
            receiver_info = receiver_results[0]
            logging.info(f"Found receiver info: {receiver_info}")
            return receiver_info
            
        except Exception as e:
            logging.error(f"Error finding receiver info: {str(e)}")
            return None
            
    def set_source_path(self, path):
        """Set the source path for scanning files"""
        self.source_path = path