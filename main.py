
from crew.crew_builder import build_crew

if __name__ == "__main__":
    crew = build_crew()
    result = crew.kickoff()
    print(result)
