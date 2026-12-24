with open("input.txt", "r") as f:
    text = f.read()

# print(len(text))

chars = sorted(list(set(text)))

# print(chars)
vocab_size = len(chars)

a = {ch:i for i, ch in enumerate(chars)}
b = {i:ch for i, ch in enumerate(chars)}

# print(a)
# print("-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-")
# print(b)

encode = lambda x : [a[i] for i in x]
# print(encode("hello"))
decode = lambda x : "".join([b[i] for i in x])
# print(decode(encode(("hello"))))

user = input("input: ")
encoding = encode(user)
decoding = decode(encoding)

print(encoding)
print(decoding)

tokens = encode(text)

with open('token.txt', 'w') as f:
    f.write(str(tokens))

print(f"Saved {len(tokens)} tokens to tokens.txt") 