from time import time
class Model:
    def __init__(self):
        pass
class Sensor:
    def __init__(self,id):
        self.ID=id
    def parse(self):
        return None

class Metric:
    def __init__(self,id):
        self.ID=id
        self.buffer = {}
    def log(self,value):
        self.buffer [time()] = value
class Process:
    def __init__(self,function):
        self.ID = function.__name__
        self._function = function
    def __call__(self,*args):
        return self._function(*args)    

class DigitalTwin:
    def __init__(self,dtmodel:Model,processes=[],sensors=[],metrics=[],):
        self.dtmodel = dtmodel
        self.sensors = {i.ID:i for i in sensors}
        self.metrics = {i.ID:i for i in metrics}
        self.procs = {i.ID:i for i in processes}

    def add_sensor(self,sensor:Sensor):
        self.sensors[sensor.ID]=sensor
    def add_metric(self,metric:Metric):
        self.metrics[metric.ID]=metric
    def add_process(self,process:Process):
        self.procs[process.ID]=process

    def sensor(self,id):
        return self.sensors[id]
    def parse_metric(self,id):
        return self.metrics[id]
    def log_metric(self,id,value):
        return self.metrics[id].log(value)
    def parse_sensor(self,id):
        return self.sensors[id].parse()