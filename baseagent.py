class BaseAgent:



    def __init__(self,name,description):
        #This stores my agents infor and the name I want 
        self.name = name
        self.description = description
    
    def run(self, task):
        return self.execute(task)

    def execute(self, task):
        raise NotImplementedError("Agents must implement execute(task).")

