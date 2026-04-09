from langchain.agents import create_react_agent, AgentExecutor, initialize_agent, AgentType
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain_core.tools import Tool

from core.helper.llm_util import init_llm
from core.tools.docker_tools import container_run_tool, image_build_tool, container_exec_cmd_tool, \
    dockerfile_generate_tool
from core.tools.failure_tools import failure_diagnosis_tool
from core.tools.file_tools import file_read_tool, file_write_tool
from core.prompts.ops_agent_prompt import prompt



class OpsAgent:
    def __init__(self, logger):
        self.logger = logger
        self.llm = init_llm()


        tools = [
            dockerfile_generate_tool,
            file_read_tool,
            file_write_tool,
            image_build_tool,
            container_run_tool,
            container_exec_cmd_tool,
            failure_diagnosis_tool,
        ]

        from langchain.memory import ConversationBufferMemory

        self.agent = initialize_agent(
            tools=tools,
            llm=self.llm,
            agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
            prompt=prompt,
            verbose=True,
            max_iterations=30
        )

    def invoke(self, query):
        response = self.agent.invoke({"input": query})
        print(f"Final Answer: {response}")