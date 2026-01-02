Ashna Jain - Oct 28, 2022
Algorithms - Group Anagrams Assignment


Description of algorithm:
This algorithm works by performing merge sort on each individual word. It then adds this sorted version along with the original version in a array
and then adds this array in place of the original word 
    Example - over simiplification:
        self.dicitionary = [word1, word2, word3]
        if sortedWord = mergesort(word1)
        self.dictionary[1] = [sortedWord, word1]

Then we perform mergeSort on the entire dictionary, which sorts by the first value of all the arrays (sortedWord). We do this because it allows us to group the anagrams so that all the same sorted versions are next to each other.

Now we can iterate through the dictionary and split whenever we see a change in sortedWord. 


Proving Algorithm:
Two words are anagrams of each other when they have the exact same letters the same amount of times. This means that if we sort the 2 words, their sorted outputs should be identical.
Words with the same letters but different amounts of each letter will have a different sorted output.
By performing mergeSort on each individual word, we now can guarantee that any 2 anagrams are represented the exact same. 
Now by performing mergeSort on the array of sorted words, we will we be able to group all the anagrams together. This is because mergeSort will sort all the words, but any words with the same representation will be grouped together in the final sorted output. This will save us time by not having to compare each sorted word with the other sorted words.
Now that we have all the words grouped together by sortedWord representation, we can iterate through the words and break them into groups based on their sorted word representation.
Instead of appending the sortedWord, we append the original word to each group, and TA-DA! We have sorted words into groups of anagrams! YAY :)


 
Runtime: 
 -N words in the dictionary
 -K letters per word

From the textbook, we know that the runtime of mergeSort is O(NlogN), where N is the number of elements in the array.
For each word, we split it into an array on size k by iterating through each letter => O(K)
For each word, we perform mergeSort on arrat of size K => O(KlogK) 
For each word, we transform array into a string of size K by iterating through each elem => O(K)
Total for all words: O(K) + O(KlogK) + O(K) <- perform this N times for N words

Perform merge sort on the entire dictionary of size N => O(NlogN)

Iterate through all arrays in the dictionary, and perform calculations => O(N)

Therefore: O(NKlogK) + O(NlogN) + O(N) = O(NKlogK) + O(NlogN)







