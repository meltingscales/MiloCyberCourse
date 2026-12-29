/* B3g, version B, part 2: this program has THREE memory bugs. Find them, and fix them.
 *
 * What it should do: print each name with a capital letter, and then the initials of the first three names.
 *
 *     ./b2_fix_initials ada king
 *     Ada
 *     King
 *     initials: AK
 *
 * It often looks right when you run it. Try more names, and the option that finds memory bugs:
 *     gcc -Wall -std=c11 -g -fsanitize=address b2_fix_initials.c -o b2_fix_initials && ./b2_fix_initials ada king
 *
 * FILLMEIN: delete this line when you have fixed all three.
 */
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    char initials[4] = "";      /* three letters and the \0 */

    for (int i = 0; i < argc - 1; i++) {
        char *copy = malloc(strlen(argv[i + 1]));
        if (copy == NULL) {
            return 1;
        }
        strcpy(copy, argv[i + 1]);
        copy[0] = (char)toupper((unsigned char)copy[0]);
        printf("%s\n", copy);
        initials[i] = copy[0];
    }
    printf("initials: %s\n", initials);
    return 0;
}
