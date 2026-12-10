from copy import copy


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        adj_list = defaultdict(list)
        all_words = copy(wordList)
        if beginWord not in wordList:
            all_words.append(beginWord)

        def is_edge(edge_from, edge_to):
            diff = 0
            for c1, c2 in zip(edge_from, edge_to):
                if c1 != c2:
                    diff += 1
            
            return diff <= 1

        for i, edge_from in enumerate(all_words):
            for j in range(i + 1, len(all_words)):
                if is_edge(edge_from, all_words[j]):
                    adj_list[edge_from].append(all_words[j])
                    adj_list[all_words[j]].append(edge_from)

        q = deque([(beginWord, 1)])
        visited = set()

        while q:
            for _ in range(len(q)):
                word, val = q.popleft()
                if word == endWord:
                    return val
                visited.add(word)

                for edge in adj_list[word]:
                    if edge not in visited:
                        q.append((edge, val + 1))
        
        return 0



        
