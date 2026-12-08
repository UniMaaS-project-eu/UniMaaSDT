from .base_components import Model

class ValidatorModel(Model): # Check if a specified expression is true for all measurements
    def validate(self,values,constraint=">0"):
        return all(eval(f"{i}{constraint}") for i in values)

class SimpleRangeModel(Model): # Checks if each sensor measurement is within a specified range
    def validate(self,values,ranges):
        return all( i<=j[1] and i>=j[0] for i,j in zip(values,ranges))


class StateFulleModel(Model): # Model based on a state machine. Used as a demo of a simple state-ful model

    #    A--b-->B--a-->A
    #           \--x-->C--a/b-->A

    def __init__(self,initstate):
        super().__init__()
        self.state=initstate
    def transition(self,event):
        if self.state == "A" and event == "b":
            self.state="B"
        if self.state == "B" and event =="a":
            self.state="A"
        if self.state == "B" and event =="x":
            self.state="C"
        if self.state =="C" and (event =="a" or event =="b"):
            self.state ="A"
    def validate(self,event):
        self.transition(event=event)

        return self.state


class PrinterModel:
    def __init__(self,config):
        super().__init__()
        self.temprange = config ["temprange"]
        self.maxwind = config ["maxwind"]
        self.maxtorque = config ["maxtorque"]
        self.maxvolt = config ["maxvolt"]
        self.minhumidity = config ["minhumidity"]
        self.wtemprange = config ["wtemprange"]
        self.wtemprange2 = config ["wtemprange2"]
        self.wtempmin = config ["wtempmin"]
        self.wtempmax = config ["wtempmax"]
        self.setstate()
    def setstate(self,printing=True,whop=False,sprinklerop=False,whtset=25):
        self.printing = printing
        self.whtset = whtset
        self.whop = whop
        self.sprinklerop = sprinklerop
        self.error = False
    def nextstate(self,marking):
        

        temp =marking["tempsensor"]
        wind =marking["windsensor"]
        torque =marking["torquesensor"]
        volt =marking["voltsensor"]
        humidity =marking["humiditysensor"]
        wtemp =marking["wtempsensor"]
        if not self.error:
            # temp check and
            # wind check and
            # water heater check

            if (not self.printing) and (temp<=self.temprange[1] and temp>= self.temprange[0]) and (wind<=self.maxwind) and (wtemp<=self.wtemprange[1] and wtemp>= self.wtemprange[0]) :
                self.printing = True
            if  self.printing and (temp>self.temprange[1] or temp < self.temprange[0] or (wind>self.maxwind) or wtemp>self.wtemprange[1] or wtemp < self.wtemprange[0]):
                self.printing = False

            # torque check and
            # voltage check

            if  (torque>self.maxtorque or volt>self.maxvolt):
                self.printing = False
                self.error = True

            # humidity check
            if  not self.sprinklerop and humidity<self.minhumidity:
                self.sprinklerop = True
            if self.sprinklerop and humidity>=self.minhumidity:
                self.sprinklerop = False


            # water heater control
            if wtemp <= self.wtempmin:
                self.whtset +=1
            if wtemp >= self.wtemprange2[0] and wtemp <= self.wtemprange2[1]:
                self.whtset -=1
            if not self.whop and wtemp < self.wtempmax:
                self.whop = True
            if self.whop and wtemp > self.wtempmax:
                self.whop = False 

        state = {
            "printing":self.printing,
            "whtset":self.whtset,
            "whop":self.whop,
            "sprinklerop":self.sprinklerop,
            "error":self.error,
        }
        if self.printing : temp+=0.1
        else:temp-=0.2
        if not self.sprinklerop:humidity-=2
        else: humidity+=5
        if self.whop:
            if wtemp<=self.whtset :wtemp+=1
            else: wtemp-=1
        else:
            wtemp-=2
        nextmarking = {
            "temp":temp,
            "wind":wind,
            "torque":torque,
            "volt":volt,
            "humidity":humidity,
            "wtemp": wtemp
        }

        return state,nextmarking