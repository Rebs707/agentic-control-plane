from app.models.tool import Tool

tools = []

def register_tool(tool: Tool):
    tools.append(tool)
    return tool

def get_tools():
    return tools
