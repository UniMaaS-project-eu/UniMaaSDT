from .base_components import Metric
import json

class JSONMetric(Metric): # Saves metric in a JSON file
    def __init__(self,ID,filename):
        super().__init__(ID)
        self.filename = filename
    def log(self,value):
        super().log(value)
        json.dump(self.buffer,open(self.filename,'w'))
class SensorMetric(JSONMetric): # Saves metric in a JSON file without buffer. Useful to update sensors
    def log(self,value):
        # super().log(value)
        json.dump(value,open(self.filename,'w'))


class KeywordMetric(Metric): # Saves metric in a specific keyword of a JSON file
    def __init__(self,ID,filename,keyword):
        super().__init__(ID)
        self.filename = filename
        self.keyword = keyword
    def log(self,value):
        # super().log(value)
        data =  json.load(open(self.filename,'r'))
        data[self.keyword] = value
        json.dump(data,open(self.filename,'w'))