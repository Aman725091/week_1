def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True
print(is_prime(7))
#########################
# #love calculater
# def love_calculater(name1,name2):
#     #combined names and convert lowercase 
#     combined_name= (name1 + name2).lower()
#     #count latter in True
#     True_count = 0
#     for letter in "true":
