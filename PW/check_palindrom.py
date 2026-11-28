def check_pelindrom(str):
    clean_str = (str.replace(" ", "")).lower()
    rev_str = clean_str[::-1]
    return rev_str==clean_str

str = input("Enter a String : ")

if check_pelindrom(str):
    print("String is Pelindrom")
else:
    print("String is not Pelindrom")