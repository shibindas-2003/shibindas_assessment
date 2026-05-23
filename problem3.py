def count_str(s):
    low_str = []

    words = s.split()

    for i in words:
        low_str.append(i.lower())

    srt = sorted(low_str)

    frq = {}

    for i in srt:
        frq[i] = frq.get(i, 0) + 1


    max_count = max(frq.values())

    for key in frq:
        if frq[key] == max_count:
            print(key,max_count)


s = "the cat and the dog and the bird"
count_str(s)