/* 3b: why people use C: speed.
 *
 * Generate N pseudo-random numbers, sort them, and print ONE line exactly like sort.py does:
 *     n=<N> min=<smallest> median=<a[N/2] after sorting> max=<largest> checksum=<see below>
 *
 * checksum = sum over i of (i+1) * a[i]  (a sorted, i from 0), taken modulo 1000000007.
 * Use unsigned long long for the checksum and apply % 1000000007 as you go, so it never overflows.
 *
 *     gcc -O2 -Wall -std=c11 sort.c -o sort && time ./sort 1000000
 *     time python sort.py 1000000
 *     time python sort.py 1000000 --pure
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

/* FILLMEIN: write a comparison function for qsort:
 *     int compare_ints(const void *a, const void *b)
 * return negative if *a < *b, 0 if equal, positive if *a > *b (cast the void pointers to const int *).
 */

int main(int argc, char **argv) {
    int n = argc > 1 ? atoi(argv[1]) : 1000000;
    if (n <= 0) {
        fprintf(stderr, "usage: %s N\n", argv[0]);
        return 1;
    }
    int *a = malloc((size_t)n * sizeof *a);
    if (a == NULL) return 1;

    /* given: the same generator as sort.py */
    uint64_t x = 42;
    for (int i = 0; i < n; i++) {
        x = (1103515245ULL * x + 12345ULL) % 2147483648ULL;
        a[i] = (int)(x % 1000000ULL);
    }

    /* FILLMEIN: sort `a` with qsort(...) and your compare function */

    /* FILLMEIN: compute the checksum and print the line */

    free(a);
    return 0;
}
