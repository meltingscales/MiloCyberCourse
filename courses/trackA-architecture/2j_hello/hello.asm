; 2j: HELLO WORLD. Print exactly:   Hello, LC-3!   followed by a newline.
;
; Strings live in memory as one character per word, ending with a 0 word: that's what .STRINGZ makes.
; PUTS prints the string whose ADDRESS is in R0. LEA R0, LABEL puts LABEL's address into R0.
; "\n" inside .STRINGZ is a newline.

        .ORIG x3000
        ; FILLMEIN: load the address of your string into R0, then print it
        HALT
        ; FILLMEIN: put your .STRINGZ here (after HALT, so the CPU never tries to run it as code!)
        .END
