def solution(sizes):
    l_answer = []
    r_answer = []
    for i in range(len(sizes)):
        l_answer.append(max(sizes[i]))
        r_answer.append(min(sizes[i]))
    return max(l_answer)*max(r_answer)
    