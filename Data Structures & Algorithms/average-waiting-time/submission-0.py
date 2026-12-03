class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        running_avg = 0.0

        bt = customers[0][0]
        for i in range(len(customers)):
            ar, ti = customers[i]
            if bt > ar:
                st = bt
            else:
                st = ar

            running_avg = ( ( i * running_avg ) + (st + ti - ar) ) / (i + 1)
            bt = st + ti

        return running_avg
        