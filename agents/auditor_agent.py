from crewai import Agent
auditor_agent = Agent(role='Auditor', goal='Review system integrity', verbose=True)
