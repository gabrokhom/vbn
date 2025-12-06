import random 

words = [ 
    "apple","banana","tiger","elephant","school","garden","friend","pencil",
    "butterfly","monkey","chocolate","rainbow","castle","rocket","planet",
    "kitten","dinosaur","flower","summer","cookie",'sand','turtle'
]

def jumbleword(word):
    wordlist = list(word)
    random.shuffle(wordlist)
    return ''.join(wordlist)

def main():
    print("welcome to the word scrumbel game! ")

    score = 0          
    chances = 5        

    for round_num in range(1, chances + 1):      
        print(f"\nRound {round_num}/{chances}")  

        myscrambleword = random.choice(words)
        myword = jumbleword(myscrambleword)
        print(f'this is youre word: {myword}')
        
        ans = input('do you need a hint? yes/no ').lower()

        while ans not in ['yes', 'no']:
            print('write: yes or no')
            ans = input('do you need a hint? yes/no ').lower()
        
        if ans == 'yes':
            print(f'the first letter of the word is: {myscrambleword[0]}')
            guess = input('guess the original word ').lower()

        elif ans == 'no':
            guess = input('guess the original word ').lower()

        if myscrambleword == guess:
            print('well done! ')
            score += 1                      
        else:
            print(f'the real word was {myscrambleword}')
    
    print("\n------------------------------")
    print(f"Game Over! Your final score is: {score}/{chances}")   
    print("------------------------------")

main()
