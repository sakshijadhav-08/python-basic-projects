def analyze_string(s):

    if s == "":
        print("String is empty")
        return

    print("Length :", len(s))

    print("Reverse String :", s[::-1])

    vowels = "aeiouAEIOU"
    count = 0

    for ch in s:
        if ch in vowels:
            count += 1

    print("Number of vowels :", count)

    print("\nCharacters with Index")

    for i in range(len(s)):
        print("Positive Index =", i,
              "Negative Index =", i-len(s),
              "Character =", s[i])


text = input("Enter a string : ")
analyze_string(text)