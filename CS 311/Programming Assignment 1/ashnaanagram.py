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
            self.dictionary = set(w.strip() for w in handle)
    
    """   
   * Implement the algorithm here. Do not change the function signature.
   *
   * @returns - List of lists, where each element of the outer list is a list containing all the words in that anagram class.
   * example: [['pots', 'stop', 'tops'], ['brake', 'break']]
    """

    #Step 1: sort individual word based on letters
            #we can sort using counting sort -> O(n)
    #word: [a0, c1, b2, a3, b4]
    #letterCount: []
    def sortWord(self, word):
        alphaDict = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6,
                'h': 7, 'i': 8, 'j': 9, 'k': 10, 'l': 11, 'm': 12, 'n': 13, 'o': 14, 
                'p': 15, 'q': 16, 'r': 17, 's': 18, 't': 19, 'u': 20, 'v': 21,
                'w': 22, 'x': 23, 'y': 24, 'z': 25}
        
        letterCount = [0] * 26
        for letter in word:
            numericAlpha = alphaDict.get(letter) 
            letterCount[numericAlpha] += 1
        #print("orig LC: ", letterCount)

        for i in range(1, len(letterCount)):
            letterCount[i] = letterCount[i] + letterCount[i-1]
        #print("altered LC: ", letterCount)
        
        sortedArr = [0] * len(word)
        for letter in word:
            numericAlpha = alphaDict.get(letter)
            indexUpperBound = letterCount[numericAlpha]
            letterCount[numericAlpha] -= 1
            sortedArr[indexUpperBound-1] = letter
        #print(sortedArr)
        sortedStr = ''
        for letter in sortedArr:
            sortedStr += letter
        #print(sortedStr)
        return sortedStr

    def getAnagrams(self):
        newDict = dict()
        for word in self.dictionary:
            sortedWord = self.sortWord(word)
            if sortedWord not in newDict:
                newDict[sortedWord] = [word]
            elif sortedWord in newDict:
                newDict[sortedWord] += [word] 
        print(newDict.values())
        return newDict.values()

    print(getAnagrams)

"""
You can use this for debugging if you wish.
"""
if __name__ == "__main__":
    pf = Anagram("dict1.txt")
    pf.getAnagrams()

