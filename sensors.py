from .base_components import Sensor
import random
from json import loads

class RandIntSensor(Sensor):    # Each mesurement is a random integer in a specified range
    def __init__(self,ID,min_r=0,max_r=10):
        super().__init__(ID)
        self.min_r = min_r
        self.max_r = max_r
    def parse(self):
        return random.randint(self.min_r,self.max_r)

class FileSensor(Sensor): # Reads measurement from a specified file - returns raw file content
    def __init__(self,ID,filename):
        super().__init__(ID)
        self.filename = filename
    def parse(self):
        return open(self.filename,'r').read()

class JSONSensor(FileSensor):   # Reads measurement from a specified JSON file
    def parse(self):
        return loads(super().parse())
class KeywordSensor(JSONSensor):   # Reads measurement from a specified JSON file
    def __init__(self,ID,filename,keyword):
        super().__init__(ID,filename=filename)
        self.keyword = keyword
    def parse(self):

        data= super().parse()
        return data[self.keyword]

class NumSensor(FileSensor): # Reads numeric measurement from a specified text file 
    def parse(self):
        return float(super().parse())

class UserInputSensor(Sensor):  # At measurement this sensor prompts the user for a value (for demo purposes)
    def parse(self):
        return input(f"{self.ID} : ")