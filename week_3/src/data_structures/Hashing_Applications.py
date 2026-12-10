'''FREQUENCY COUNTING'''
# numbers = [4, 5, 4, 6, 5, 4]

# count={}

# for i in numbers:
#     if i in count:
#         count[i]+=1
#     else:
#         count[i]=1
# print(count)


'''Duplicate Detection using Hashing'''

# def find_duplicates(numbers):
#     seen=set()
#     duplicates=set()

#     for i in numbers:
#         if i not in seen:
#             seen.add(i)
#         else:
#             duplicates.add(i)
#     return duplicates

# numbers = [5, 7, 5, 8, 7, 9, 5]
# print(find_duplicates(numbers))


'''Two Sum solution'''

# def two_sum(numbers, target):
#     seen = {}

#     for i in range(len(numbers)):
#         current = numbers[i]
#         needed = target - current

#         if needed in seen:
#             return [seen[needed], i]

#         seen[current] = i

#     return []

# numbers = [2, 7, 11, 15]
# target = 9

# print(two_sum(numbers, target))


'''Grouping Anagrams using Hashing'''

def group_anagrams(words):
    groups = {}

    for word in words:
        key = ''.join(sorted(word))

        if key in groups:
            groups[key].append(word)
        else:
            groups[key] = [word]

    return list(groups.values())


words = ["eat", "tea", "tan", "ate", "nat", "bat"]

print(group_anagrams(words))


'''longest_consecutive'''

# def longest_consecutive(numbers):
#     num_set = set(numbers)
#     longest = 0

#     for num in num_set:
#         if num - 1 not in num_set:
#             current = num
#             count = 1

#             while current + 1 in num_set:
#                 current += 1
#                 count += 1

#             longest = max(longest, count)

#     return longest