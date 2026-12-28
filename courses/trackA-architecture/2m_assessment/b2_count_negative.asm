; A2m, version B: count the negative numbers.
;
; The grader puts:
;     R1 = address of the first number (e.g. x4000)
;     R2 = how many numbers there are (at least 1)
; When you HALT:  R0 = how many of the numbers are smaller than 0.
;
; Try it from the main course folder:
;     py grader/lc3.py run courses/trackA-architecture/2m_assessment/b2_count_negative.asm --set R1=x4000 --set R2=3 --mem x4000=5 --mem x4001=#-2 --mem x4002=9
; (With these three numbers, R0 is 1.)

        .ORIG x3000
        ; FILLMEIN
        HALT
        .END
