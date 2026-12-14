"""LEVEL: Beginner to Intermediate. Lists and tuples."""
import copy

nums = [5, 2, 8]
nums.append(1)
nums.insert(0, 9)
nums.extend([4, 4])
print(nums, nums.index(8), nums.count(4))
nums.remove(4)
print(nums.pop(), nums)
print(sorted(nums), nums)            # sorted() returns a new list
nums.sort(reverse=True)              # sort() changes the list
print(nums, nums[1:3], nums[::2], min(nums), max(nums), sum(nums))

# Comprehensions
print([n * n for n in nums if n > 2])
matrix = [[r * c for c in range(1, 4)] for r in range(1, 4)]
print(matrix)
print([list(col) for col in zip(*matrix)])      # transpose
print([x for row in matrix for x in row])       # flatten

# Copying nested lists
shallow = copy.copy(matrix)
deep = copy.deepcopy(matrix)
matrix[0][0] = 100
print(shallow[0][0], deep[0][0])     # 100 1

# Tuples cannot change; good for fixed records
point = (3, 4)
x, y = point
head, *tail = (1, 2, 3)
print(x, y, head, tail, {point: "home"})

# TRY IT: remove duplicates from a list but keep the order.
