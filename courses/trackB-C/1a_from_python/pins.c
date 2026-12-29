/* B1a: which PINs are strong?
 *
 * The program gets two numbers, and prints one line for each PIN from the first to the last:
 *
 *     ./pins 4828 4830
 *     pin 4828: sum 22, strong
 *     pin 4829: sum 23, strong
 *     pin 4830: sum 15, weak
 *
 * Build and run it in this folder:
 *     gcc -Wall -std=c11 pins.c -o pins && ./pins 4828 4830
 */
#include <stdio.h>
#include <stdlib.h>

/* The sum of all digits: 4829 gives 4 + 8 + 2 + 9 = 23. The number is never negative.
 * n % 10 is the last digit, and n / 10 is the number without its last digit. */
int digit_sum(int n) {
    /* FILLMEIN: a while loop */
    return 0;
}

/* 1 when the PIN is 1000 or more AND its digit sum is 20 or more. Otherwise 0. */
int is_strong(int pin) {
    /* FILLMEIN: an if */
    return 0;
}

int main(int argc, char **argv) {
    if (argc != 3) {
        printf("usage: ./pins FIRST LAST\n");
        return 1;
    }
    int first = atoi(argv[1]);      /* atoi turns the text "4828" into the number 4828 */
    int last = atoi(argv[2]);

    /* FILLMEIN: a for loop from first to last (both included) that prints the lines */
    printf("%d %d\n", first, last);      /* delete this line when you have the loop */
    return 0;
}
