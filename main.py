import random
import hangman_list 

from hangman_art import hangman_stages, hangman_logo


print(hangman_logo)


pcchosen_word = random.choice(hangman_list.word_list)

length_pcchosen_word = int(len(pcchosen_word))
display = []
display_length=0

for n in range(0, length_pcchosen_word):
       display.append("_")

       

userguessed =[]
fail_try = -1
life=6
while life >0 :
    userguess = input("Guess a letter : ").lower()

    if userguess in userguessed:
      print(f"you have already guessed {userguess}")
      print("".join(display))
    
      
    
    if userguess not in pcchosen_word:
          if userguess not in userguessed:
            print(f"you've guessed the letter {userguess}, that's not in the word. you lose a life.")      
            life-=1
            fail_try+=1
            userguessed.append(userguess)
            print("".join(display))
            print(hangman_stages[fail_try])
            
    else:
          for position in range(length_pcchosen_word) : 
              if userguess == pcchosen_word[position] :                        
                  display[position]=userguess   
                  userguessed.append(userguess) 
          print("".join(display))                           
          print(hangman_stages[fail_try])
          

    if "_" not in display :
        print("you've won!")
        break
    
else:
     print("you've lost")
