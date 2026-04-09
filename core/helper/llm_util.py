from langchain.chat_models import init_chat_model
from core.helper.io_util import load_yaml
from langchain_google_genai import ChatGoogleGenerativeAI

def init_llm():
    # llm_cfg_path = f"./config/llm_cfg.yaml"
    #
    # llm_cfg = load_yaml(llm_cfg_path)
    # llm = init_chat_model(
    #     model=llm_cfg["MODEL"],
    #     openai_api_key=llm_cfg["API_KEY"],
    #     openai_api_base=llm_cfg["API_BASE"],
    #     temperature=0,
    #     seed=42
    # )
    #
    # return llm
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key="AIzaSyCsMFnvWCH4JfjweHtke2r3BoKhiQIlDPc",
    )
    return llm

# from langchain_openai import ChatOpenAI
# # 如果还想用配置文件，就保留这一行
# from core.helper.io_util import load_yaml


# def init_llm():
#     # 方式一：直接在代码里写（示例里用占位符，实际换成你的 key）
#     llm = ChatOpenAI(
#         model="gpt-4o",              # 这里换成 poloai 那边支持的模型名
#         api_key="sk-NyiTFkWTnHGuF25INh29qiWM3KPONCoRV08o4Sht0kcCedUN",     # 换成你自己的 sk- 开头的 key
#         base_url="https://poloai.top/v1", # 代理地址
#         temperature=0,
#         max_retries=2,
#     )
#     return llm
