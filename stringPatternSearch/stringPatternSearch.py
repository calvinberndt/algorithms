import time


def stringPatternSearch(p, m, t, n):
    '''
    This function implements the string pattern search algorithm.
    It takes in the pattern, the size of the pattern, the text, and the size of the full input text.
    It returns the index of the first occurrence of the pattern in the text.
    '''
    for i in range(n-m+1):
        j = 1
        while j <= m and t[i+j-1] == p[j-1]:
            j += 1
        if j > m:
            return i
    return -1

def testRunTime(p, m, t, n):
    '''
    This function tests the run time of the string pattern search algorithm.
    It takes in the pattern, the size of the pattern, the text, and the size of the full input text.
    It returns the result of the string pattern search algorithm and the time it took to run.
    '''
    start_time = time.time()
    result = stringPatternSearch(p, m, t, n)
    end_time = time.time()
    return result, end_time - start_time

print(testRunTime("abc", 3, "abcdef", 6))