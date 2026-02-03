def jaccard_similarity(text1, text2):
    set1 = set(text1.lower().split())
    set2 = set(text2.lower().split())

    if not set1 or not set2:
        return 0

    return len(set1 & set2) / len(set1 | set2)
