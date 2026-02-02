
from crewai import Crew
from agents.architect_agent import architect_agent
from agents.backend_agent import backend_agent
from agents.ai_agent import ai_agent
from agents.auditor_agent import auditor_agent
from agents.devops_agent import devops_agent
from tasks.architecture_task import architecture_task
from tasks.backend_task import backend_task
from tasks.ai_task import ai_task
from tasks.audit_task import audit_task
from tasks.deploy_task import deploy_task

def build_crew():
    return Crew(
        agents=[architect_agent, backend_agent, ai_agent, auditor_agent, devops_agent],
        tasks=[architecture_task, backend_task, ai_task, audit_task, deploy_task],
        verbose=True
    )
