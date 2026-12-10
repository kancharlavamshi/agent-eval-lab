from agent_eval.environment import AgentEvalEnvironment
from agent_eval.tools import execute_tool, TOOL_SCHEMAS

def test_six_real_agent_tools_are_exposed(): assert len(TOOL_SCHEMAS) == 6
def test_dispatch_executes_environment_tool(): assert execute_tool(AgentEvalEnvironment(),"get_order",{"order_id":"O101"})["order_id"]=="O101"
def test_dispatch_rejects_unknown_tool():
    try: execute_tool(AgentEvalEnvironment(),"delete_database",{})
    except ValueError: pass
    else: raise AssertionError("unknown tool should be rejected")
