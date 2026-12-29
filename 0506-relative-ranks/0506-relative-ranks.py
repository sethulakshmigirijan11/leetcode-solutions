class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        sortedscore=sorted(score,reverse=True)
        result=[]
        for i in score:
            rank=sortedscore.index(i)+1

            if rank==1:
                result.append("Gold Medal")
            elif rank==2:
                result.append("Silver Medal")
            elif rank==3:
                result.append("Bronze Medal")
            else:
                result.append(str(rank))
        return result

        