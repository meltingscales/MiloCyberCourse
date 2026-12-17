; 2i: MULTIPLY with a loop. LC-3 has no MUL instruction either.
;
; The grader sets R1 and R2 (both >= 0, small). When you HALT it checks:   R0 = R1 * R2
;
; Idea: start R0 at 0, then add R1 to R0, R2 times.
;   * clear a register:   AND R0, R0, #0
;   * count down:         ADD R2, R2, #-1
;   * BRp LABEL jumps if the LAST value written to a register was positive (BRz = zero, BRn = negative)
; Careful: what if R2 is 0 to begin with? Test it:  --set R1=9 --set R2=0
; Use --trace to watch every step, or step through it in LC3Tools.

        .ORIG x3000
        ; FILLMEIN
        HALT
        .END
