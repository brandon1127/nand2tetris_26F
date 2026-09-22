// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Fill.asm

// Runs an infinite loop that listens to the keyboard input. 
// When a key is pressed (any key), the program blackens the screen,
// i.e. writes "black" in every pixel. When no key is pressed, 
// the screen should be cleared.


(START)
@SCREEN
D = A
@CUR 
M = D //Save the first address of the screen in the current address
@KBD
D = M // Load the value of keyboard
@WHITE
D; JEQ // Set color white if the keyboard isn't pressed
@BLACK
0;JMP // Set color black if the keyboard is pressed

(BLACK)
@COLOR
M = -1 // -1 is 16 bits of all 1s
@LOOP
0;JMP

(WHITE)
@COLOR
M = 0 // 0 is 16 bits of all 0s
@LOOP
0;JMP

(LOOP)
@COLOR
D = M // Loads Color in D
@CUR
A = M // Load address stored in CUR to A Register
M = D // Update the word at the current address
@CUR
M = M + 1 // Save the new current address
D = M
@KBD
D = D - A // will be 0 if we reach the keyboard
@START
D; JEQ
@LOOP
0;JMP



