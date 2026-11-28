# This file defines the basic structure of our funding data.
# The hierarchy is:
# Priority -> Regulation -> Funding Criterion -> Project
 
 
class Priority:
    # A Priority is the highest category.
    # The EU restriction/limit is set at this level.
    def __init__(self, name, eu_limit):
        self.name = name
        self.eu_limit = eu_limit
 
        # Each Priority can contain multiple Regulations.
        # The list starts empty and Regulations are added later.
        self.regulations = []
 
 
class Regulation:
    # Regulations are subcategories inside a Priority.
    def __init__(self, name):
        self.name = name
 
        # Each Regulation can contain multiple Funding Criteria.
        self.funding_criteria = []
 
 
class FundingCriterion:
    # A Funding Criterion can for example represent a type of applicant.
    # The funding rate set by the Ministry belongs to this level.
    def __init__(self, name, funding_rate):
        self.name = name
        self.funding_rate = funding_rate
 
        # Each Funding Criterion can contain multiple Projects.
        self.projects = []
 
 
class Project:
    # The Project is the lowest level of the hierarchy.
    # For now we only store its name and total cost.
    def __init__(self, name, project_cost):
        self.name = name
        self.project_cost = project_cost