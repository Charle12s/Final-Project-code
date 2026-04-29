import tkinter as tk

import winsound
score = 0


print("Welcome to the Soccer Quiz!")

answer = input("1. How many players are on a soccer team on the field? ")

if answer == "11":

    print("Correct!")

    score += 1

else:

    print("Wrong!")


answer = input("2. What body part can't touch the ball (except the goalkeeper)? ")

if answer.lower() == "hands":

    print("Correct!")

    score += 1

else:

    print("Wrong!")


answer = input("3. What is it called when a player scores three goals? ")

if answer.lower() == "hat trick":

    print("Correct!")

    score += 1

else:

    print("Wrong!")



answer = input("4. What color card sends a player off? ")

if answer.lower() == "red":

    print("Correct!")

    score += 1

else:

    print("Wrong!")



print("Quiz finished! Your score:", score)





window = tk.Tk()

window.title("Quiz Result")

label = tk.Label(window, text="Your score: " + str(score))

label.pack()

if score >= 3:

    message = tk.Label(window, text="Great job!")

    message.pack()

    

    img = tk.PhotoImage(file="soccer.png")

    panel = tk.Label(window, image=img)

    panel.pack()

    



    winsound.PlaySound("cheer.wav", winsound.SND_FILENAME)



else:

    message = tk.Label(window, text="Keep practicing!")

    message.pack()

    

    img = tk.PhotoImage(file="try_again.png")

    panel = tk.Label(window, image=img)

    panel.pack()

     winsound.Beep(500, 500)



window.mainloop()
