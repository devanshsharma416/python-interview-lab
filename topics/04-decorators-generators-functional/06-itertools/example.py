"""itertools tour: python3 example.py"""

import itertools as it
import operator
import sys

print("count   :", list(it.islice(it.count(100, 5), 4)))
print("cycle   :", list(it.islice(it.cycle(["server1", "server2"]), 5)), "(round robin)")
print("repeat  :", list(it.repeat("x", 3)))
print("chain   :", list(it.chain([1, 2], (3,), "ab")))
print("flatten :", list(it.chain.from_iterable([[1, 2], [3], [4, 5]])))
print("islice  :", list(it.islice((x * x for x in it.count()), 2, 6)))
print("zip_long:", list(it.zip_longest("abc", [1], fillvalue="-")))
print("pairwise:", [b - a for a, b in it.pairwise([10, 13, 19, 20])], "(differences)")
if sys.version_info >= (3, 12):
    print("batched :", list(it.batched(range(7), 3)))

print("takewhile:", list(it.takewhile(lambda x: x < 5, [1, 3, 6, 2])))
print("dropwhile:", list(it.dropwhile(lambda x: x < 5, [1, 3, 6, 2])))
print("compress :", list(it.compress("abcdef", [1, 0, 1, 0, 1, 1])))

sales = [("north", 10), ("south", 5), ("north", 7), ("east", 3), ("south", 8)]
sales.sort(key=operator.itemgetter(0))                     # groupby se pehle sort!
for region, rows in it.groupby(sales, key=operator.itemgetter(0)):
    print(f"groupby  : {region:<6} total={sum(r[1] for r in rows)}")
print("RLE      :", [(k, len(list(g))) for k, g in it.groupby("aaabbc")])

print("accumulate:", list(it.accumulate([5, 3, 8, 1])), "| running max:", list(it.accumulate([5, 3, 8, 1], max)))
print("starmap  :", list(it.starmap(pow, [(2, 3), (3, 2)])))

items = [1, 2, 3]
print("product      :", len(list(it.product(items, repeat=2))), list(it.product("ab", [0, 1])))
print("permutations :", list(it.permutations(items, 2)))
print("combinations :", list(it.combinations(items, 2)))
print("comb_w_repl  :", list(it.combinations_with_replacement(items, 2)))

a, b = it.tee(iter([1, 2, 3]))
print("tee:", list(a), list(b))
