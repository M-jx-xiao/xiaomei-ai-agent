import os
from dotenv import load_dotenv
from openai import OpenAI
from store import collection

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

question = "退货运费谁出？"
results = collection.query(query_texts=[question], n_results=3)
context = "\n".join(results["documents"][0])

prompt = f"""你是小美商城的客服助手。
只能根据下面的规则回答；如果规则里没有答案，就说“我不确定，请联系人工客服”。
回答后另起一行，写出依据的规则标题。

规则：
{context}

客户问题：{question}"""

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": prompt}],
)

print("\n客服回答：")
print(response.choices[0].message.content)