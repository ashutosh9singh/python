def vowel_freq_counter(string):
    vowel_count=0
    vowel="aeiouAEIOU"
    for i in string:
        if i in vowel:
            vowel_count+=1
    return vowel_count     
    
#taking input 
string=input("enter the string to revrse: ")

#calling function
vowel_count=vowel_freq_counter(string)
print(f"Number of vowels:{vowel_count}")
