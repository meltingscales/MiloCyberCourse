; 2l: SHOUT. Read what the user types and echo it back in UPPERCASE.
;
; Loop: GETC reads one character into R0 (it does NOT echo it to the screen).
;   * if it's a newline (x0A, decimal 10): print a newline and HALT
;   * if it's a lowercase letter 'a'..'z' (x61..x7A): subtract x20 to make it uppercase
;   * print it with OUT (OUT prints the character in R0)
; Everything that isn't a lowercase letter is printed unchanged.
;
; Try it:  python grader/lc3.py run shout.asm --input "hack the planet\n"
; Hint: you can't ADD a big constant like #-97 directly (imm5 is -16..15), so keep constants in memory:
;     NEG_A   .FILL #-97        then   LD R4, NEG_A

        .ORIG x3000
        ; FILLMEIN
        HALT
        .END
