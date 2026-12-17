; 2h: SUBTRACT. LC-3 has no SUB instruction!
;
; The grader sets R1 and R2. When you HALT it checks:   R0 = R1 - R2
;
; Hint: R1 - R2 = R1 + (-R2), and in two's complement  -X = NOT(X) + 1.
; You only need NOT and ADD. Try not to change R1 or R2 (use another register, like R3).

        .ORIG x3000
        ; FILLMEIN
        HALT
        .END
