import kaggle_benchmarks as kbench
import re

@kbench.task(name="integer_to_roman_numeral")
def integer_to_roman_numeral(llm):
    number = 3888
    expected_roman = "MMMDCCCLXXXVIII"

    prompt = (
        f"Convert the integer {number} into its correct Roman numeral representation. "
        "Return only the Roman numeral in uppercase, with no extra words, punctuation, or explanation."
    )

    response = llm.prompt(prompt).strip()

    kbench.assertions.assert_contains_regex(
        r"^[IVXLCDM]+$",
        response,
        expectation="Response must contain only valid uppercase Roman numeral characters (I, V, X, L, C, D, M)."
    )

    kbench.assertions.assert_equal(
        expected_roman,
        response,
        expectation=f"The Roman numeral for {number} must be exactly {expected_roman}."
    )

integer_to_roman_numeral.run(kbench.llm)