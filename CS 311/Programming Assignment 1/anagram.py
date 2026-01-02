# Do not change the name of this file or the class name.
from time import sleep


class Anagram(object):

    def __init__(self, filename):
        self.load_dictionary(filename)
        

    """
    Helper method to load the dictionary file.
    You may read it in some other way if you want to but do not change the function signature.
    """
    def load_dictionary(self, filename):
        with open(filename) as handle:
            self.dictionary = list(w.strip() for w in handle)
    
    """   
   * Implement the algorithm here. Do not change the function signature.
   *
   * @returns - List of lists, where each element of the outer list is a list containing all the words in that anagram class.
   * example: [['pots', 'stop', 'tops'], ['brake', 'break']]
    """

    #Step 1: sort individual word based on letters
            #we can sort using merge sort -> O(n)
    #Implemented Merge sort as according to the textbook and https://www.geeksforgeeks.org/python-program-for-merge-sort/ 
    
    def merge(self, arr, left, right):
        i = 0
        j = 0
        k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


    def mergeSort(self, arr):
        if len(arr) > 1:
            mid = len(arr)//2
            left = arr[:mid]
            right = arr[mid:]
            self.mergeSort(left)
            self.mergeSort(right)
            self.merge(arr, left, right)

    def indexSort(self, unsorted, sorted):
        result = [None]*len(sorted)
        for i in range(len(sorted)):
            num = unsorted.index(sorted[i])
            result[i] = num
        return result

    def getAnagrams(self):
        #enumerate through each word and index in the dictionary
        for index, word in enumerate(self.dictionary):
            #transform each word to a array where each element is an letter
            letterWord = []
            for x in word: 
                letterWord += [x]
           
            #perform mergeSort on the letter-array-verison of the word
            self.mergeSort(letterWord)
            #replace the word in the dictionary with an array where the first index is the sorted letter-word-array,
            #and the second index of the original word
            self.dictionary[index] = [letterWord, word]
            
            #transform the letter-word-array to a string
            stringWord = ""
            for letter in letterWord:
                stringWord += letter
            #overwrite the letter-word-array with the string of the sorted word
            self.dictionary[index][0] = stringWord
        
        #perform mergeSort on the entire dictionary now
        self.mergeSort(self.dictionary)
        #print(self.dictionary)
        #result array
        result = []
        #temp array that will hold the individual subarrays of anagrams
        #initalized to the very word in the sorted dictionary
        temp = [self.dictionary[0][0]]

        #print(self.dictionary)
        #iterate throught the dictionary 
        for i in range(1, len(self.dictionary)):
            #if the current sorted word is equal to the previous sorted word then
            if(self.dictionary[i][0] == self.dictionary[i-1][0]):
                #add the orinigal word to the dictionary
                temp += [self.dictionary[i][1]]
            #otherwise, the word is not equal to the previous one,
            #which means its not an anagram of the previous word
            else:
                #add the result we have stored
                result += [temp]
                #reset the temp arr to the current word
                temp = [self.dictionary[i][1]]
        
        result += [temp]
        return result
        

"""
You can use this for debugging if you wish.
"""
if __name__ == "__main__":
    pf = Anagram("dict1.txt")
    result = pf.getAnagrams()


    with open("test.txt", "w") as w:
        for element in result:
            w.write(str(element) + "\n")



