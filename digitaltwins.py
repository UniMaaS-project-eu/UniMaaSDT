from .base_components import DigitalTwin,Process
from time import sleep
from json import dumps

class ValidatorDigitalTwin(DigitalTwin):
    def modelvalidate(self,measurements = []):
        if len(measurements) == 0: measurements = [self.parse_sensor(i) for i in self.sensors]
        print(f"measurements:{measurements}")

        res = self.dtmodel.validate(values=measurements,constraint = ">0")
        print(f"res : {res}")
        self.log_metric("m1",res)
        return res
    def __init__(self,sensors,metrics):
        from .models import ValidatorModel as Model
        super().__init__(Model(),sensors=sensors,metrics=metrics)
        self.add_process(Process(self.modelvalidate))        

class TempPressDigitalTwin(DigitalTwin):
    def validate(self):
        measurements = [self.parse_sensor(i) for i in self.sensors]
        print(f"measurements:{measurements}")

        res = self.dtmodel.validate(values=measurements,ranges=[self.temprange,self.pressrange])
        print(f"Operational : {res}")
        self.log_metric("m1",res)

    def livesim(self,every=1):
        while True:
            self.validate()
            sleep(every)

    def __init__(self,tempsensor,presssensor,operationalmetric,temprange=(0,100),pressrange=(1,10)):
        from .models import SimpleRangeModel as Model
        super().__init__(Model(),sensors=[tempsensor,presssensor],metrics=[operationalmetric])
        self.temprange = temprange
        self.pressrange = pressrange

        self.add_process(Process(self.validate))        

class InputDigitalTwin(DigitalTwin):
    def validate(self):
        measurements = [self.parse_sensor(i) for i in self.sensors]
        print(f"measurements:{measurements}")

        res = self.dtmodel.validate(measurements[0])
        print(f"STATE : {res}")

    def livesim(self,every=1):
        while True:
            self.validate()
            # sleep(every)

    def __init__(self,inputsensor,initsate="A"):
        from .models import StateFulleModel as Model
        super().__init__(Model(initstate=initsate),sensors=[inputsensor])
        self.add_process(Process(self.validate))        

class ANV3DCPDigitalTwin(DigitalTwin):
    def logmetrics(self,state):
        
        self.log_metric("printingmetric",state["printing"])
        self.log_metric("whtsetmetric",state["whtset"])
        self.log_metric("whopmetric",state["whop"])
        self.log_metric("sprinkleropmetric",state["sprinklerop"])
        self.log_metric("errormetric",state["error"])

    def validate(self):
        marking = {i:self.parse_sensor(i) for i in self.sensors}
        print(f"measurements:")
        print(f'{dumps(marking, indent=4)}')

        res,_ = self.dtmodel.nextstate(marking=marking)
        print(res)

        print(f'{dumps(res, indent=4)}')

        self.logmetrics(res)

    def simulate(self,horizon=0,every=1,sensorsmetric=None):

        step = 0
        while horizon==0 or step<horizon:
            marking = {i:self.parse_sensor(i) for i in self.sensors}

            print(f"measurements:")
            print(f'{dumps(marking, indent=4)}')
            res,marking = self.dtmodel.nextstate(marking=marking)
            self.logmetrics(res)
            if sensorsmetric is not None:
                sensorsmetric.log(marking)
            sleep(every)



    def livesim(self,every=1):
        while True:
            self.validate()
            sleep(every)


    def __init__(self,tempsensor,windsensor,torquesensor,voltsensor,humiditysensor,wtempsensor,printingmetric,whtsetmetric,whopmetric,sprinkleropmetric,errormetric,config="default"):
        from .models import PrinterModel as Model
        if config =="default":
            config = {
            "temprange": (15,30),
            "maxwind":40,
            "maxtorque" : 100,
            "maxvolt" : 220,
            "minhumidity" : 40,
            "wtemprange" : (25,28),
            "wtemprange2" : (28,35),
            "wtempmin" : 20,
            "wtempmax" : 35
            }
        super().__init__(Model(config),sensors=[tempsensor,windsensor,torquesensor,voltsensor,humiditysensor,wtempsensor],metrics=[printingmetric,whtsetmetric,whopmetric,sprinkleropmetric,errormetric])

        self.add_process(Process(self.validate))        
