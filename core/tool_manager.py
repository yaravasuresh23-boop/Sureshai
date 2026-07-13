# core/tool_manager.py

TOOLS = {}

def register(name, tool):
    TOOLS[name] = tool

def get(name):
    return TOOLS.get(name)