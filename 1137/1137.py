class Solution:
    def tribonacci(self, n: int) -> int:
        if n==0:
            return 0
        elif n==1:
            return 1
        elif n==2:
            return 1

        first_number=0
        second_number=1
        third_number=1

        for i in range(3,n+1):
            fourth_number=first_number+second_number+third_number

            first_number=second_number
            second_number=third_number
            third_number=fourth_number
        return fourth_number