# This will hold and define the actual things/relationships/amounts etc
# -----------------------------------------------------------------------



class Priority:                                 # Defining what a priority is
    def __init__(self, name, eu_limit):
        self.name = name
        self.eu_limit = eu_limit
        self.regulations = []

class Regulation:
    def __init__(self, name):
        self.name = name
        self.funding_criteria = []


class FundingCriterion:
    def __init__(self, name, funding_rate):
        self.name = name
        self.funding_rate = funding_rate
        self.projects = []


class Project:
    def __init__(self, name, project_cost):
        self.name = name
        self.project_cost = project_cost