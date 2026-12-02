import math

from collections import Counter

with open('input.txt') as file:
    id_counter = Counter(file.read().splitlines())
    items = [int(x[0]) for x in id_counter.most_common()[-3:]]
    result = math.prod(items)
    print(result)
