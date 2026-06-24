class Player:
    def __init__(self, id, name, speed_score, technique_score, goal_score):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.__average_score = self.calculate_average()
        self.__performance_type = self.classify_performance()
        
    @property
    def average_score(self):
        return self.__average_score
    
    @property
    def performance_type(self):
        return self.__performance_type
        
    def calculate_average(self):
        return (self.speed_score * 0.3) + (self.technique_score * 0.4) + (self.goal_score * 0.3)
    
    def classify_performance(self):
        if self.average_score < 5.0:
            return "Dự bị yếu"
        elif self.average_score < 6.5:
            return "Trung bình"
        elif self.average_score < 8.0:
            return "Tốt"
        else:
            return "Ngôi sao"
        
    def update_player(self, speed_score, technique_score, goal_score):
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        
        self.__average_score = self.calculate_average()
        self.__performance_type = self.classify_performance()

        