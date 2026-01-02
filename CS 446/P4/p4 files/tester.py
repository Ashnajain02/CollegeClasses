import gzip
import json
import math
from pydoc import doc

data = {'corpus': 
    [{
    "playId" : "p1",
    "sceneId" : "s0",
    "sceneNum" : 0,
    "text" : "the quick brown fox jumps over the laxy dog"
    },  {
    "playId" : "p1",
    "sceneId" : "s1",
    "sceneNum" : 1,
    "text" : "ashna is the coolest person ever the end "
    }, {
    "playId" : "p3",
    "sceneId" : "s2",
    "sceneNum" : 2,
    "text" : "ashna ashna jain the quick brown fox jumps over the laxy dog"
    }]}

inverted_index = dict()
k1 = 1.8
k2 = 5
b = 0.75

Nplay = 0

dl = dict()
avdl = 0
C = 0
u = 300

for elem in data['corpus']:
    playID = elem['playId']
    sceneID = elem['sceneId']
    sceneNum = elem['sceneNum']
    text = elem['text'].split()

    if playID not in dl:
        dl[playID] = 0
        
    dl[playID] += len(text)
    C += len(text)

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



query = ["ashna", "jain"]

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

print(num_occurance_query_in_play(query, 's0'))