def normalize_answer(answer):
    return " ".join(answer.casefold().strip().strip(".!?").split())


def is_correct(answer, accepted_answers):
    normalized = normalize_answer(answer)
    return bool(normalized) and normalized in {
        normalize_answer(candidate) for candidate in accepted_answers
    }
