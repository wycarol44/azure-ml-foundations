
def edit_distance(reference, hypothesis):

    rows = len(reference) + 1
    cols = len(hypothesis) + 1

    dp = [
        [0] * cols
        for _ in range(rows)
    ]

    for i in range(rows):
        dp[i][0] = i

    for j in range(cols):
        dp[0][j] = j

    for i in range(1, rows):
        for j in range(1, cols):

            cost = (
                0 if reference[i - 1] == hypothesis[j - 1]
                else 1
            )

            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost
            )

    return dp[-1][-1]


def calculate_cer(reference, hypothesis):

    distance = edit_distance(
        reference,
        hypothesis
    )

    if len(reference) == 0:
        return 0.0 if len(hypothesis) == 0 else 1.0

    return distance / len(reference)


def calculate_wer(reference, hypothesis):

    ref_words = reference.split()
    hyp_words = hypothesis.split()

    distance = edit_distance(
        ref_words,
        hyp_words
    )

    if len(ref_words) == 0:
        return 0.0 if len(hyp_words) == 0 else 1.0

    return distance / len(ref_words)
