import os
from crewai import Agent, Task, Crew, Process,LLM
import streamlit as st
from textwrap import dedent
from agents import Travel_Agents
from tasks import travel_Tasks


class TripCrew():
    def __init__(self, origin,cities,travel_dates,interests):
         self.origin = origin
         self.cities = cities
         self.date_range = travel_dates
         self.interests = interests
    def run(self):
        # Define your custom agents and tasks in agents.py and tasks.py
        agents = Travel_Agents()
        tasks = travel_Tasks()
        Manager = LLM(model="gemini/gemini-2.0-flash-exp", temperature=0.7)

        # Define your custom agents and tasks here
        Expert_travel_agent = agents.Expert_travel_agent()
        city_selection = agents.city_selection()
        Local_tour_guide = agents.Local_tour_guide()

        # Custom tasks include agent name and variables as input
        trip_plan = tasks.trip_plan(
            Expert_travel_agent,
            self.cities,
            self.date_range,
            self.interests
        )

        identify_city = tasks.Identify_city(
            city_selection,
            self.origin,
            self.cities,
            self.date_range,
            self.interests
        )
        gather_city_info = tasks.Gather_city(
            Local_tour_guide,
            self.cities,
            self.date_range,
            self.interests

        )
        

        # Define your custom crew here
        crew = Crew(
            agents=[Expert_travel_agent, city_selection,Local_tour_guide],
            tasks=[trip_plan, identify_city,gather_city_info],
            verbose=True,
            process= Process.hierarchical,
            manager_llm= Manager
        )

        result = crew.kickoff()
        return result


# This is the main function that you will use to run your custom crew.
st.title("Trip Planner Crew")

origin = st.text_input("From where will you be traveling from?")
cities = st.text_input("What are the cities options you are interested in visiting?")
date_range = st.text_input("What is the date range you are interested in traveling?")
interests = st.text_input("What are some of your high level interests and hobbies?")

if st.button("Plan Trip"):
    with st.spinner("Planning your trip..."):
        trip_crew = TripCrew(origin, cities, date_range, interests)
        result = trip_crew.run()
    st.markdown("## Here is your Trip Plan")
    st.write(result)