# dictionary is a allow duplication element and it is a collection or unorder element only before 3.7 version after 3.7 version it is a a store  order data.
# and it is a mutable and unique keys store 
# and it is a  keys immutable 
# and it is a denoted symbols is {}
# marks = {
#     "hindi":27,
#     "maths":40,
#     "English":500,
# }
# Membership Operator
# print("English" in marks)
# print("Englishska" in marks)
# print("Sanskrit" not in marks)


# ----------------
# methods
# keys()
# values()
# item()
marks = {
    "hindi":27,
    "maths":40,
    "English":50,
    "Maths":40,
    "Sanskrit":60,
    "Social Science":50,
}
    # for sub in marks.keys():
    #     print(f"{sub} = {marks[sub]}")
# ----------
# for details in marks.items():
#     print(details[0],details[1])
# -----------------------------
for k,v in marks.items():
    print(f"{k} = {v}")