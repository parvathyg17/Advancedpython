d = {"name": "Parvathi", "age": 21, "place": "Mavelikkara"}
di=d.keys()
vi=d.values()
it=d.items()
print(di)
print(vi)
print(it)

# when we want to get first and last keys in dict we need to convert it to list or tuple then call by index ,

# for k,v in d.items():
#     if k=="age" and v > 20:
#         print(v)
# tp=tuple(di)
# print(tp)
# fst=tp[0]
# lst=tp[-1]
# print(fst)
# print(lst)

#remove the key holding the smallest value
ls1={"a":10,"b":5,"c":13,"d":4}
print(ls1["d"])

small_key = min(ls1, key = ls1.get)   # find key with smallest value
ls1.pop(small_key)                    # remove that key

print(ls1)
print("first key:",ls1["a"])

# st=ls1.values()
# vs=list(st)

# print(vs)
# mix=vs[0]

# for i in vs:
#     if i < mix:
#         mix=i
# print(mix)

dic1={"name":"parvathi","age":23}
extra={"a":1,"b":2}
c={**dic1,**extra}
print(c)


s="happy"
rev=""
for ch in s:
    rev = ch +rev
print(rev)