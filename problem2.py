def pd(str):
    new_str = ""
    for i in str.lower():
        if i in " ,.":
            pass
        else:
            new_str+=i

    rev_str = ""
    for i in range(len(new_str)-1,-1,-1):
        rev_str+=new_str[i].lower()

    if new_str == rev_str:
        print("Palindrome")
    else:
        print("Not Palindrome")
