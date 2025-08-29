String = input("String_input : ").strip()
comb_size = int(input("Size : ")) # Must be Less than the Size of String
stk = [([],0)]
result = []
while stk:

    comb,ind = stk.pop()

    if len(comb) == comb_size:
        result.append(''.join(comb))
        continue
    
    for i in range(len(String) - 1,ind - 1,-1): # for backward try - range(ind,len(String)) in for
        stk.append((comb + [String[i]],i + 1))

print(result)
