from text_utils import clean_text, word_count

 new_fix
assert clean_text("  Hello Roahn  ") == "hello roahn"


assert clean_text("  Hello August  ") == "hello august"
assert clean_text("Hello\tAugust\n") == "hello august"
 main
assert word_count("Open source tools") == 3

print("All tests passed")
