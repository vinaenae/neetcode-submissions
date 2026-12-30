class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        adj_list = defaultdict(list)
        wordList.append(beginWord)
        for i in range(len(wordList)):
            for j in range(len(wordList[i])):
                new = wordList[i][:j] + "*" + wordList[i][j+1:]
                adj_list[new].append(wordList[i])
        print(adj_list)
        
        d = collections.deque([beginWord])
        visit = set([beginWord])
        num = 1 
        while d:
            for _ in range(len(d)):
                word = d.popleft() 
                for j in range(len(word)):
                    cons = word[:j] + "*" + word[j+1:]
                    if cons in adj_list:
                        if endWord in adj_list[cons]:
                            return num + 1
                        else:
                            for i in range(len(adj_list[cons])):
                                if adj_list[cons][i] not in visit:
                                    visit.add(adj_list[cons][i])
                                    d.append(adj_list[cons][i])
            num += 1
        return 0

        # visit = (bat, sat, bag, dag, )
        # sat, bag
        # dag

        # visit = (cat, bat, bag, sag, dag)
        #bat, bag, sag, 
                    

                            