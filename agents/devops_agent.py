from crewai import Agent
devops_agent = Agent(role='DevOps', goal='Deploy and monitor system', verbose=True)
