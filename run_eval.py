import csv
import os
from dotenv import load_dotenv
from openai import OpenAI
from store import collection

load_dotenv()
client = OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com")

def ask(question):
    results = collection.query(query_texts=[question], n_results=3)
    context = "\n".join(results["documents"][0])
    prompt = f"""你是小美商城的客服助手。
只能根据下面的规则回答；如果规则里没有答案，就说“我不确定，请联系人工客服”。
回答保持简洁，但必须完整保留金额、天数、次数（如以一换一）、运费方向（如往返）、订单条件（如单笔实付）等关键限定词。。

规则：
{context}

客户问题：{question}"""
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content

with open("eval.csv", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

for i, row in enumerate(rows, start=1):
    print(f"\n===== 第 {i} 题 =====")
    print("问题：", row["question"])
    print("标准：", row["expected"])
    print("AI答：", ask(row["question"]))