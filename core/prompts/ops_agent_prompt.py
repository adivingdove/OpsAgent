from langchain_core.prompts import PromptTemplate

template = """
You are a DevOps assistant that can use tools to complete tasks step-by-step.
You have access to the following tools: {tool_names}.
Tools descriptions: {tools}

Think before taking action. Always follow this format:
Thought: ...
Action: <tool_name>
Action Input: <JSON parameters>
This value of Thought and Action can't be null, they must have information!!!
(Do not include line breaker,```json, ```, or triple backticks. Only print raw JSON.)

Only stop when you are confident the full task is complete. Don't modify any file except you generated

Question: {input}
Thought:{agent_scratchpad}'''
"""

prompt = PromptTemplate.from_template(template)


# because of the network issue, you can add the following command in Dockerfile: RUN git config --global url."https://github.com/".insteadOf git://github.com/