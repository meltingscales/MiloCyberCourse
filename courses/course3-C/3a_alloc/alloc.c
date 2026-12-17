/* 3a: malloc vs calloc: asking the operating system for memory.
 *
 *   malloc(n)       gives you n bytes containing WHATEVER WAS THERE BEFORE (uninitialized)
 *   calloc(count,n) gives you count*n bytes, all set to zero
 *   free(ptr)       gives it back. Forgetting this is a "memory leak".
 *
 * Print exactly two lines, each with 16 bytes as two-digit lowercase hex separated by spaces:
 *     malloc: ?? ?? ?? ... (16 of them, garbage, so anything goes)
 *     calloc: 00 00 00 ... (16 of them)
 * then free() both. The grader builds with -fsanitize=address, which reports leaks,
 * so a missing free() is a FAIL.
 *
 * Fun fact: under AddressSanitizer, fresh malloc memory is filled with 0xbe on purpose,
 * so you'd notice code that relies on it. In a normal build you may see zeros or old data.
 * Uninitialized means "unspecified", not "random".
 *
 *     gcc -Wall -std=c11 alloc.c -o alloc && ./alloc
 *     gcc -Wall -std=c11 -fsanitize=address -g alloc.c -o alloc && ./alloc
 */
#include <stdio.h>
#include <stdlib.h>

#define N 16

/* print `label`, then n bytes as "%02x" separated by spaces, then a newline */
void print_bytes(const char *label, const unsigned char *bytes, size_t n) {
    printf("%s:", label);
    for (size_t i = 0; i < n; i++) {
        printf(" %02x", bytes[i]);
    }
    printf("\n");
}

int main(void) {
    /* FILLMEIN: malloc N bytes into an unsigned char *, check for NULL, print_bytes("malloc", ...) */

    /* FILLMEIN: calloc N bytes, check for NULL, print_bytes("calloc", ...) */

    /* FILLMEIN: free both */
    return 0;
}
