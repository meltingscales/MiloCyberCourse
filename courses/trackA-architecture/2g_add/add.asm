; 2g: your first LC-3 program. ADD two numbers.
;
; The grader puts numbers in R1 and R2, runs your program from x3000, and when it HALTs checks:
;     R0 = R1 + R2
;
; Try it:  python grader/lc3.py run courses/trackA-architecture/2g_add/add.asm --set R1=3 --set R2=4
; or load it into LC3Tools, set R1/R2 by double-clicking them, and step through it.

        .ORIG x3000
        ; FILLMEIN: one instruction goes here
        HALT
        .END
