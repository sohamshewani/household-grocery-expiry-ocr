# config.py
import os
class Config:
    @staticmethod
    def get_config_path():
        return os.path.join(os.getcwd(), 'config.json')