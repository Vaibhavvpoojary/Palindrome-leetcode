class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        total = numBottles

        while numBottles >= numExchange:
            newbottles = numBottles // numExchange
            rem = numBottles % numExchange
            total = total + newbottles
            numBottles=newbottles+rem

        return total