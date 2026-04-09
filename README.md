# OpsAgent

This is an agent which is designed to automate the deployment and testing of a given repository.

The project structure is shown as follows:

```
├── config
│   ├── llm_cfg.yaml
│   └── search_cfg.yaml
├── core
│   ├── agent_builder.py
│   ├── helper
│   │   ├── io_util.py
│   │   ├── llm_util.py
│   │   ├── logger.py
│   │   └── serper_uti.py
│   ├── prompts
│   │   ├── dockerfile_gen_prompt.py
│   │   ├── failure_diagnosis_prompt.py
│   │   └── ops_agent_prompt.py
│   └── tools
│       ├── docker_tools.py
│       ├── failure_tools.py
│       └── file_tools.py
├── main.py
├── output
│   └── logs
│       ├── test1.log
│       ├── test2.log
│       ├── test3.log
│       └── test4.log
├── requirements.txt
```

## Getting started

1. install requirements

```
pip install requirements.txt
```

2. configuration

​	fill the fields in `/config/llm_cfg.py` and `/config/search_cfg.py`

```
# llm_cfg.py
SOURCE:   "OpenAI"
MODEL:    "gpt-4o-2024-05-13"
API_KEY:  ""
API_BASE: ""


# search_cfg.py (serper)
SEARCH_API_KEY:  ""
```

3. execute script

```
python main.py
```

## Output

All logs are stored in `OpsAgent/output/logs`

These logs record inference process of multiple tests

## Experience

During the DevOps process, multiple failures occurred. The agent's classic solutions are summarized as follows:

**1. Failed to connect to GitHub when building the image from the `Dockerfile`**

- **Solution**: After diagnosis, the agent added the following line to the `Dockerfile` to resolve the issue:

```
RUN git config --global url."https://github.com/".insteadOf git://github.com/
```

**2. Encountered `npm ERR! missing script: start` when running a container from the image**

- **Solution 1**: The agent diagnosed the issue and modified the `package.json` file by adding a `start` script:

```json
"scripts": {
    ...
    "start": "vue-cli-service serve"
},
```

**Solution 2**: The agent diagnosed the issue and modified the `Dockerfile`, changing the startup command to:

```
CMD ["npm", "run", "dev"]
```

## Result

![image-20250713105147985](C:\Users\theor\AppData\Roaming\Typora\typora-user-images\image-20250713105147985.png)

![image-20250713104930365](C:\Users\theor\AppData\Roaming\Typora\typora-user-images\image-20250713104930365.png)

![image-20250713104916928](C:\Users\theor\AppData\Roaming\Typora\typora-user-images\image-20250713104916928.png)

```
Observation: Exit code: 0

 Output:
PASS tests/unit/utils/validate.spec.js
  Utils:validate
    ✓ validUsername (2ms)
    ✓ validURL (1ms)
    ✓ validLowerCase
    ✓ validUpperCase
    ✓ validAlphabets

Test Suites: 1 passed, 1 total
Tests:       5 passed, 5 total
Snapshots:   0 total
Time:        1.44s
Ran all test suites matching /tests\/unit\/utils\/validate.spec.js/i.
```

