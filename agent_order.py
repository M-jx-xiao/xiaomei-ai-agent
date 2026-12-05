import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from orders import get_order

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

# 1. 给 AI 看的“工具菜单”（告诉它有个查订单工具，需要提供 order_id）
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_order",
            "description": "根据订单号查询商品名称、订单状态和物流单号",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "纯数字订单号，如 1001"}
                },
                "required": ["order_id"],
            },
        },
    }
]

question = "帮我查一下999号订单发的什么快递"

messages = [
    {"role": "system", "content": "你是小美商城客服。遇到订单查询请调用工具，严禁编造订单信息。"},
    {"role": "user", "content": question},
]

# 2. 第一轮：把客户问题 + 工具菜单发给 AI，看它要不要调工具
res1 = client.chat.completions.create(model="deepseek-chat", messages=messages, tools=tools)
msg = res1.choices[0].message

if msg.tool_calls:
    call = msg.tool_calls[0]
    args = json.loads(call.function.arguments)
    print("👉 [幕后揭秘] AI 申请调用函数：", call.function.name, "| 抠出的参数：", args)

    # 3. Python 真正去查 orders.py，拿到结果
    tool_result = get_order(args["order_id"])
    print("👉 [幕后揭秘] Python 查库结果：", tool_result)

    # 4. 第二轮：把查到的真数据塞回给 AI，让它说人话回复客户
    messages.append(msg)
    messages.append({"role": "tool", "tool_call_id": call.id, "content": tool_result})
    res2 = client.chat.completions.create(model="deepseek-chat", messages=messages)
    print("\n💬 客服最终回答：", res2.choices[0].message.content)
else:
    print("\n💬 客服直接回答：", msg.content)