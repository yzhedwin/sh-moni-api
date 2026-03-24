from service.config import qwen_client, deepseek_client

async def qwen_chat(message: str):
  try:
    response = qwen_client.chat.completions.create(
        model="qwen-plus",  
        messages=[
            {'role': 'system', 'content': 'You are a helpful assistant.'},
            {'role': 'user', 'content': message}
        ]
    )
    return {"content": response.choices[0].message.content, "tokens": response.usage.total_tokens}
  
  except Exception as e:
      print(f"Error message: {e}")
      print("See: https://www.alibabacloud.com/help/model-studio/developer-reference/error-code")

async def deepseek_chat(message: str):
  response = deepseek_client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content":  message},
    ],
    stream=False
)
  return {"content": response.choices[0].message.content, "tokens": response.usage.total_tokens}
  