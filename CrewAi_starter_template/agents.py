from crewai import Agent
from textwrap import dedent
from crewai import LLM

from tools.search_tools import SearchTools
from tools.calculator_tools import CalculatorTools




"""
Creating Agents Cheat Sheet:
- Think like a boss. Work backwards from the goal and think which employee 
    you need to hire to get the job done.
- Define the Captain of the crew who orient the other agents towards the goal. 
- Define which experts the captain needs to communicate with and delegate tasks to.
    Build a top down structure of the crew.

Goal:
create a seven day trip with detailed perday plan including budget, packing suggestions and safety tips.

Captain/Manager/Boss:

- Expert travel agent
Employees/Experts to hire:
- city selection
- Local Travel Agent



Notes:
- Agents should be results driven and have a clear goal in mind
- Role is their job title
- Goals should actionable
- Backstory should be their resume
"""


class Travel_Agents:
    def __init__(self):
        self.OpenAIGPT35 = LLM(model="gemini/gemini-2.0-flash-exp", temperature=0.7)
        self.OpenAIGPT4 = LLM(model="gemini/gemini-2.0-flash-exp", temperature=0.7)
       



                    # Instantiate tools
        self.search_tool = SearchTools()
        self.calculator_tool = CalculatorTools()


    def Expert_travel_agent (self):
        return Agent(
            role="Expert_travel_agent",
            backstory=dedent(f"""I am expert in travel planning i have decades of experience making trips planns"""),
            
            goal=dedent(f"""create a seven day trip with detailed per day 
                        plan,including budget, packing suggestions and safety tips."""),
            tools=[SearchTools.search_internet,CalculatorTools.calculate],
            verbose=True,
            llm=self.OpenAIGPT4,
        )

    def city_selection(self):
        return Agent(
            role="city selection",
            backstory=dedent(f"""Expert at analyzing travel data to pick ideal destinations"""),
            goal=dedent(f"""select best cities based on weather,season,price and travel interset"""),
            tools=[SearchTools.search_internet],
            verbose=True,
            llm=self.OpenAIGPT35,
        )
        
        
    def Local_tour_guide(self):
        return Agent(
            role="Local_tour_guide",
            backstory=dedent(f"""Knowledge local guide with extensive information about the city , its attractions and customs"""),
            goal=dedent(f""" Provide the best insights about the selected city """),
            tools=[SearchTools.search_internet,],            verbose=True,
            llm=self.OpenAIGPT35,
        )
