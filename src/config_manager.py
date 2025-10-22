import os
import json
import logging

class ConfigManager:
    def __init__(self, config_path):
        self.config_path = config_path
        self.config = {"source_paths": {}}
        
    def load_config(self):
        """Load the configuration file or create it if it doesn't exist"""
        try:
            if not os.path.exists(self.config_path):
                default_config = {
                    "source_paths": {
                        "ZC_D": "",
                        "ZC_R": "",
                        "ZC_P": "",
                        "ZC_F": ""
                    }
                }
                with open(self.config_path, 'w') as f:
                    json.dump(default_config, f, indent=4)
            
            with open(self.config_path, 'r') as f:
                self.config = json.load(f)
                
        except Exception as e:
            logging.error(f"Error loading configuration: {str(e)}")
            
    def save_config(self):
        """Save the current configuration"""
        try:
            with open(self.config_path, 'w') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            logging.error(f"Error saving configuration: {str(e)}")
            
    def get_source_path(self, zc_type):
        """Get source path for specific ZC type"""
        return self.config["source_paths"].get(zc_type, "")
        
    def set_source_path(self, zc_type, path):
        """Set source path for specific ZC type"""
        self.config["source_paths"][zc_type] = path