def sort(gifts):
    for count in range(len(gifts)):
        gift = gifts.pop()
        position = 0
        while position < count and gifts[position] < gift:
            position += 1
        gifts.insert(position, gift)
        print(gifts)
list = [12, 54, 29, 6767, 21, 59, 58]
sort(list)
print("sorting done")
