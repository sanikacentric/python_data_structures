##1) Top-K Frequent Tokens (logs/outputs)

##Why (GenAI): Rank most common prompts/queries/responses to cache or analyze.
##Prompt: Given a list of strings tokens and integer k, return the k most frequent.
##Idea: Counter + min-heap (or most_common).#

from collections import Counter  #Counter is like a dictionary that counts how many times each element appears in a list (or any iterable).Its python library
import heapq  #mports the heapq module, which provides functions to use a heap queue (priority queue).#By default, Python’s heapq is a min-heap (smallest element comes first).
                
def top_k_freq(tokens, k):
    freq= Counter(tokens)
    heap =[]

    for tok, c in freq.items():

        if(len(heap)<k):
            heapq.heappush(heap,(c,tok))

        else :
        
             if c > heap[0][0] :
                heapq.heapreplace(heap,(c, tok))

# highest frequency first
    return [tok for _, tok in sorted(heap, key=lambda x: (-x[0], x[1]))]        
                
if __name__== "__main__":
   tokens =["apple", "banana", "apple", "orange", "banana", "apple"]

   k=2

   print(top_k_freq(tokens, k))
