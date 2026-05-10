import timeit
from kpm import kmp_search
from bm import boyer_moore_search
from rk import rabin_karp_search

with open("text.txt", "r", encoding="utf-8") as file:
    text = file.read()

pattern_existed = "Precision and recall" # 3 words with 9-3-6 letters
pattern_not_existed = "Knowledge and reason" # # 3 words with 9-3-6 letters

def kmp_search_check(pattern):
    return timeit.timeit(lambda: kmp_search(text, pattern), number=1000)

def boyer_moore_search_check(pattern):
    return timeit.timeit(lambda: boyer_moore_search(text, pattern), number=1000)

def rabin_karp_search_check(pattern):
    return timeit.timeit(lambda: rabin_karp_search(text, pattern), number=1000)

print(f"KMB result with existed pattern: {kmp_search(text, pattern_existed)}")
print(f"BM result with existed pattern: {boyer_moore_search(text, pattern_existed)}")
print(f"RK result with existed pattern: {rabin_karp_search(text, pattern_existed)}")
print(f"KMB result with non existed pattern: {kmp_search(text, pattern_not_existed)}")
print(f"BM result with non existed pattern: {boyer_moore_search(text, pattern_not_existed)}")
print(f"RK result with non existed pattern: {rabin_karp_search(text, pattern_not_existed)}")
print("")
print(f"KMB search with existed pattern: {kmp_search_check(pattern_existed):.2f} seconds")
print(f"BM search with existed pattern: {boyer_moore_search_check(pattern_existed):.2f} seconds")
print(f"RK search with existed pattern: {rabin_karp_search_check(pattern_existed):.2f} seconds")
print(f"KMB search with non existed pattern: {kmp_search_check(pattern_not_existed):.2f} seconds")
print(f"BM search with non existed pattern: {boyer_moore_search_check(pattern_not_existed):.2f} seconds")
print(f"RK search with non existed pattern: {rabin_karp_search_check(pattern_not_existed):.2f} seconds")
