from itertools import product

def solution(users, emoticons):

    s = [10, 20, 30, 40]

    # 할인율 조합하는 리스트 만들기
    sale = list(product(s, repeat=len(emoticons)))

    result = []

    # 할인율 조합마다 가입자 수와 총판매액 구하기
    for i in sale:
        t_price = 0
        count = 0

        for k in range(len(users)):
            price = 0

            # 사용자 한 명의 구매 비용 계산
            for j in range(len(emoticons)):
                if users[k][0] <= i[j]:
                    price += (100-i[j])*emoticons[j]//100

            # 가입 기준 금액 이상이면 플러스 가입
            if price >= users[k][1]:
                count += 1
            else:
                t_price += price

        result.append([count, t_price])

    return max(result)