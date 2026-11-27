def reversed_word(word):
	reversed = ""
	for value in word:
		reversed = value + reversed

	return reversed

result = reversed_word("toggle")
print(result)

