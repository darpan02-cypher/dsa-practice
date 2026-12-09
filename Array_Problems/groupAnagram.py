#using Sorting
def groupAnagrams(strs):
    anagrams = {} # using a dictionary to store the anagrams ; we havenot used defaultdict here because we want to return a list of lists at the end so defaultdict will not be useful here
    for word in strs:
        sorted_word = ''.join(sorted(word)) # sorting the word to get the key for the anagrams
        if sorted_word in anagrams:
            anagrams[sorted_word].append(word)
        else:
            anagrams[sorted_word] = [word] # if the sorted word is not in the dictionary, we create a new key with the sorted word and assign the value as a list containing the original word
    return list(anagrams.values())