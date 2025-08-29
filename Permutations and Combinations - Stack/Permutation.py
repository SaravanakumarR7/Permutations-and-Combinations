String = input("String_input : ").strip()
perm_size = int(input("Size : ")) # Must be Less than the Size of the input String
stk = [([],set())] # can also use deque from collections package
result = set()

while stk:

    perm,ind = stk.pop()

    if len(perm) == perm_size:
        result.add(''.join(perm))
        continue

    for i in range(len(String)):
        if i not in ind:
            stk.append((perm + [String[i]],ind | {i}))

print(result)
