# #this programm is love calculater 
# # name1 = input("Enter the first person:")
# # name2 = input("enter the second person:")
# def calculater_love_score(name1,name2):
#     #combine names and conver in to lowercase
#     combined_names = (name1 + name2).lower()
#     #count letter in True
#     true_count = 0
#     for letter in "true":
#         true_count += combined_names.count(letter)
#     #count letter in love
#     love_count = 0
#     for letter in "love":
#         love_count += combined_names.count(letter )
#     love_score = int(str(true_count) + str(love_count))
   
#     print(f"your love scored is {love_score}")
# calculater_love_score("Aman","nidhi")

def calculate_love_score(name1, name2):
    # Combine and convert to lowercase
    combined = (name1 + name2).lower()

    # Count letters in "TRUE"
    true_count = sum(combined.count(char) for char in "true")

    # Count letters in "LOVE"
    love_count = sum(combined.count(char) for char in "love")

    # Combine the counts
    love_score = int(str(true_count) + str(love_count))

    print(f"Your love score is {love_score}")
calculate_love_score("aman","nidhi")