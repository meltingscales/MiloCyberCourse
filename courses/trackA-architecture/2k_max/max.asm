; 2k: find the LARGEST number in an array.
;
; The grader puts:
;     R1 = address of the first number (e.g. x4000)
;     R2 = how many numbers there are (at least 1)
; When you HALT:  R0 = the largest (signed) number in the array.
;
; LDR R3, R1, #0   loads the word at address R1 into R3. ADD R1, R1, #1 moves to the next one.
; To compare A and B, compute A - B (see 2h) and check the condition codes with BRn / BRzp.
;
; Try it:  python grader/lc3.py run max.asm --set R1=x4000 --set R2=3 --mem x4000=5 --mem x4001=#-2 --mem x4002=9

        .ORIG x3000
        ; FILLMEIN
        HALT
        .END
