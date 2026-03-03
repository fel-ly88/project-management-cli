class Project:
    def __init__(self,title):
        self.title = title
        self.tasks = []
        
    def add_task(self, task):
        self.tasks.append(task)