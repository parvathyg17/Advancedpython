#anagram
s1, s2 = "listen", "soilent"
s3=sorted(s1)
s4=sorted(s2)
if s3==s4:
    print("its anagram")
else:
    print("its not")


