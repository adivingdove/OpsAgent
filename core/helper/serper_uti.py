from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import Tool
from core.helper.io_util import load_yaml


def init_search_util():
    search_cfg_path = f"./config/search_cfg.yaml"
    search_cfg = load_yaml(search_cfg_path)

    search = GoogleSerperAPIWrapper(serper_api_key=search_cfg["SEARCH_API_KEY"])
    # search_tool = Tool(
    #         name="web_search_tool",
    #         func=search.run,
    #         description="""Search the web to find potential reasons and solutions for system failures, error messages, or unknown issues.
    # This tool should be used as the FIRST STEP whenever a failure or error message is encountered."""
    #     )
    return search

# search_tool = init_search_tool()
# res = search_tool.invoke("what's the weather today")
# print(res)