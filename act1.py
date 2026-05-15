class Robot:
    def __init__(self, name):
        self.name = name

    def name_introduction(self, name):
        print(f"Hi! I am a robot, and my name is {self.name}.")

tom = Robot("Tom")  
jerry = Robot("Jerry")
tom.name_introduction("Tom")
jerry.name_introduction("Jerry")
