from text_utils import clean_text, word_count

assert clean_text("  Hello August") == "hello August"
assert word_count("rudranil") == 1
print("All tests passed")
