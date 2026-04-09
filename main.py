from datetime import datetime
from urllib3 import request
from core.helper.logger import get_logger
from core.agent_builder import OpsAgent

import random
import numpy as np
import os
from core.helper.llm_util import init_llm

def random_seed(seed):
    random.seed(seed)
    np.random.seed(seed)

def main():
    random_seed(42)
    log_dir = f"./output/logs"

    logger = get_logger(save_dir=log_dir, task_name=f"gitAgent")

    ops_agent = OpsAgent(logger)
    user_input = """1. Read the requirements in vue-paper-dashboard/README.md and outputs a Dockerfile for the project
    2. Runs the Dockerfile to build a Docker image named vue-paper-dashboard and runs a container (exposing external port 8080) based on the image.
    """
    # 3. Executes the test command npx jest tests/unit/utils/validate.spec.js inside the container my-vue-container.

    ops_agent.invoke(user_input)


if __name__ == "__main__":
    main()