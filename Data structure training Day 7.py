#sort dictionary by  key or value
#write a function to sort a dictionary by keys or values in ascending or descending order
# def sort_dict(d, by='key', order='asc'):
#     # if dictionary is empty
#     if not d:
#         return {}

#     if by == 'key':
#         sorted_items = sorted(d.items(), key=lambda x: x[0], reverse=(order == 'desc'))
#     elif by == 'value':
#         sorted_items = sorted(d.items(), key=lambda x: x[1], reverse=(order == 'desc'))
#     else:
#         return {}

#     return dict(sorted_items)


# # Example input
# data = {"A":1, "B":2, "C":3}

# # If you want empty output, pass empty dictionary
# print(sort_dict({}, by='key', order='asc'))


#count the number of non-Empty valus in a dictionary
#qrite the function to count the number of non-empty valus in a dictionary
# def count_non_empty(d):
#     count = 0
#     for value in d.values():
#         if value not in ("", None):
#             count += 1
#     return count


# # Example input
# data = {"A":1, "B":"", "C":3, "D":None, "E":"File"}

# print(count_non_empty(data))


