from commands.commands import execute_command
from agents.registry import register

def command_agent(text):
    """
    Only routes input to command system
    """
    return execute_command(text)

# register agent
register(command_agent)