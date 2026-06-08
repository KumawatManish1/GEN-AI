import tiktoken #library by openAI  

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey there! My name is Manish Kumawat"

tokens = enc.encode(text)        #encoder

print(f"Tokens: {len(tokens)} \nTokens: {tokens}")

decoded = enc.decode([25216, 1354, 0, 3673, 1308, 382, 3265, 1109, 81689, 57598]) #decoder

print("Decoded", decoded)