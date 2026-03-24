def calculate_f1(
        true_positive: int,
        false_negative: int,
        false_positive: int,
        true_negative: int,
    ) -> float:
    if true_positive == 0 or true_negative == 0:
        return 0.0
    precision = true_positive / (true_positive + false_positive)
    recall = true_positive / (true_positive + false_negative)

    print(f'precision: {precision} and recall: {recall}')
    return (2 / (
            1 / precision + 1 / recall
        ))

if __name__ == "__main__":
    print(f'f1 score: {calculate_f1(
        true_positive=84,
        false_negative=9,
        false_positive=2,
        true_negative=5,
    )}')