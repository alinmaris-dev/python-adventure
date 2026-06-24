from pathlib import Path
from urllib.parse import urlparse

def isCorrectStatus(status):
    return status in ('200', '301')

def isExcludedResource(resource):
    excluded = {'.png', '.jpg', '.jpeg', '.gif', '.sh', '.svg'}
    resourceSuffix = Path(urlparse(resource).path).suffix
    return resourceSuffix in excluded

def readFile():
    with open('apache_logs.txt', encoding='UTF-8') as file:
        return file.readlines()

def parseLines():
    parsedLines = []
    uniqueSet = set()
    fileContent = readFile()
    for line in fileContent:
        if not line.strip():
            continue
        words = line.split()
        
        status = words[8]
        timestamp = words[3]
        verb = words[5]
        resourceType = words[6]
        if isCorrectStatus(status) and not isExcludedResource(resourceType):
            if resourceType not in uniqueSet:
                uniqueSet.add(resourceType)
                parsedLines.append(timestamp + '] '+ verb + ' ' + resourceType + ' ' + status)

    return parsedLines

result = parseLines()

with open('output.txt', 'w', encoding='UTF-8') as outputFile:
    for line in result:
        outputFile.write(line + '\n')

