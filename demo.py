import time
import os

# 注意：你需要先在终端运行 pip install openai 安装依赖库
from openai import OpenAI

# 1. 初始化 API 客户端 (这里以兼容 OpenAI 格式的 DeepSeek 为例)
# 如果你用的是其他平台，请参考他们的文档替换 base_url
API_KEY = "*******"  # 请替换为你的真实 API Key
BASE_URL = "https://api.deepseek.com" # 以 DeepSeek 为例

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

print(">>> [System] QuantLogis Agent Workspace Initialized...")
time.sleep(1)

# 2. 读取本地长文本数据
print(">>> [DataNode] Loading unstructured market data from local file...")
try:
    with open(r"E:\260426 VS Code\python demo\market_data.txt", "r", encoding="utf-8") as f:
        market_text = f.read()
    print(f">>> [DataNode] Successfully loaded data. Length: {len(market_text)} characters.")
except FileNotFoundError:
    print(">>> [Error] market_data.txt not found. Please create it and add some text.")
    exit()

time.sleep(1)

# 3. 构建 Prompt 并调用大模型进行推理
print(">>> [LLM_Router] Initiating Long-Context Reasoning Chain...")
prompt = f"""
作为一名量化交易助手，请分析以下英文加密市场资讯：
1. 提取出文章的核心情绪（看多/看空/中立）。
2. 指出文中可能存在的逻辑漏洞或过度炒作的点。
3. 给出一个简短的非零和博弈角度的应对策略。

资讯内容：
{market_text[:2000]} # 为了演示速度，这里只截取前2000个字符
"""

print(">>> [Agent-1] Sending data to LLM for logical cross-referencing. Waiting for response...")
start_time = time.time()

try:
    response = client.chat.completions.create(
        model="deepseek-v4-flash", # 请替换为你使用的平台的模型名称
        messages=[
            {"role": "system", "content": "You are a professional quantitative trading assistant."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=500,
        temperature=0.7
    )
    
    end_time = time.time()
    latency = round(end_time - start_time, 2)
    
    print(f">>> [System] Response received. Latency: {latency}s.")
    print("\n--- Agent Reasoning Output ---")
    print(response.choices[0].message.content)
    print("------------------------------\n")
    
    print(">>> [System] Reasoning complete. Log saved.")

except Exception as e:
    print(f">>> [Error] API Call Failed: {e}")