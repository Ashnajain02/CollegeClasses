#Ashna Jain
#Project 3: Inverted Index

import gzip
import json
import math
import os
import sys
import time 



inverted_index = dict()

def num_occurance_word_in_play(word, document):
    for play in inverted_index[word]:
        for scene in inverted_index[word][play]:
            if scene == document:
                return inverted_index[word][play][scene]
    return 0

def num_occurance_query_in_play(query, document):
    result = []
    for word in query:
        result += [num_occurance_word_in_play(word, document)]
    return result

def total_word_occurances(word):
    num = 0
    for play in inverted_index[word]:
        for scene in inverted_index[word][play]:
            num += inverted_index[word][play][scene]
    return num

 
#query collection.json.gz queries.tsv outputFile
if __name__ == '__main__':
    # Read arguments from command line, or use sane defaults for IDE.
    argv_len = len(sys.argv)
    inputFile = sys.argv[1] if argv_len >= 2 else 'shakespeare-scenes.json.gz'
    queriesFile = sys.argv[2] if argv_len >= 3 else 'trainQueries.tsv'
    outputFile = sys.argv[3] if argv_len >= 4 else 'ashnaQueries.results'
    
    size_of_scene = dict()

    with gzip.open(inputFile, "rt") as file:
        data = json.load(file)

        for elem in data['corpus']:
            playID = elem['playId']
            sceneID = elem['sceneId']
            sceneNum = elem['sceneNum']
            text = elem['text'].split()

            size_of_scene[sceneID] = len(text)

            for word in text: 
                if inverted_index.get(word) == None: 
                    inverted_index[word] = dict()
                    inverted_index[word][playID] = dict() 
                    inverted_index[word][playID][sceneID] = 1
                elif word in inverted_index and playID not in inverted_index[word].keys():
                    inverted_index[word][playID] = dict() 
                    inverted_index[word][playID][sceneID] = 1
                elif word in inverted_index and sceneID not in inverted_index[word][playID].keys():
                    inverted_index[word][playID][sceneID] = 1
                else:
                    inverted_index[word][playID][sceneID] += 1
       
        with open(outputFile, 'a') as file:
                file.write(str(total_word_occurances("hope")))
                file.write(" ")
                file.write(str(total_word_occurances("dream")))
                file.write(" ")
                file.write(str(total_word_occurances("sleep")))
                file.write("\n")

        with open(queriesFile, "r") as file:

            for query in file:
                elem = query.rstrip().split(' ')
                
                queryName = elem[0]
                sceneName = elem[1]
                inputQuery = elem[2:]

                result = num_occurance_query_in_play(inputQuery, sceneName)
                
                with open(outputFile, 'a') as file:
                    file.write(queryName)
                    file.write('\t')
                    file.write(sceneName)
                    file.write('\t')
                    file.write(str(size_of_scene[sceneName]))
                    file.write('\t')
                    file.write(str(result))
                    file.write('\n')
                