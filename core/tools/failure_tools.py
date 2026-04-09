from langchain_core.tools import tool
from core.helper.llm_util import init_llm
from core.prompts.failure_diagnosis_prompt import prompt_template
from core.helper.serper_uti import init_search_util
# from proxy_setting import setup_proxy
llm = init_llm()
# setup_proxy("http://127.0.0.1:7890")

@tool("failure_diagnosis_tool")
def failure_diagnosis_tool(failure_msg: str):
    """
    identify the failure reason and suggest a solution

    Args:
        failure_msg: details about current failure
    """
    search_tool = init_search_util()

    # Format the prompt with the failure message
    search_res = search_tool.run(failure_msg)
    prompt = prompt_template.format(failure_msg=failure_msg, search_res=search_res)

    # Call the LLM with the prompt
    # setup_proxy("http://127.0.0.1:7890")
    response = llm.invoke(prompt)
    return response.content