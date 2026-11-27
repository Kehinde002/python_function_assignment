def vowels_checker(word):
    vowels = "aeiouAEIOU"
    count_vowel = 0

    for letter in vowels:
	    if letter in word:
	        count_vowel += 1
    return count_vowel
		
user_input = vowels_checker("pineapple")

print(user_input)


