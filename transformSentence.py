#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'transformSentence' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING sentence as parameter.
#

def transformSentence(sentence):
    # Write your code here
    word = sentence.split()
    result = []
    
    for letter in word:
        transformed = letter[0]
        for i in range(1, len(letter)):
            prev = letter[i-1].lower()
            curr = letter[i]
            
            if prev < curr.lower():
                transformed += curr.upper()
            elif prev > curr.lower():
                transformed += curr.lower()
            else:
                transformed += curr
        result.append(transformed)
    return " ".join(result)

if __name__ == '__main__':
    sentence = input("Enter a sentence: ")
    print(transformSentence(sentence))

