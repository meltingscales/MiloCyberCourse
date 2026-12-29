/* B3g, version A, part 1: a list of computers with their open ports.
 *
 *     ./a1_hosts web-01 3 printer 9 laptop 0
 *     web-01: 3
 *     printer: 9
 *     laptop: 0
 *     total: 12
 *     most open: printer
 *
 * Build and run it in this folder:
 *     gcc -Wall -std=c11 -g -fsanitize=address a1_hosts.c -o a1_hosts && ./a1_hosts web-01 3 printer 9
 */
#include <stdio.h>
#include <stdlib.h>

/* FILLMEIN: struct Host with two fields: name (room for 16 chars, the \0 included), and open_ports (an int). */

/* FILLMEIN: struct Host make_host(const char *name, int open_ports)
 * Fill in a struct Host, and return it. A name that's too long is cut to 15 letters. */

/* FILLMEIN: int total_ports(const struct Host *hosts, int count)
 * All open ports of `count` hosts together. */

/* FILLMEIN: const struct Host *most_open(const struct Host *hosts, int count)
 * The ADDRESS of the host with the most open ports. If two have the same number, the first of them.
 * count is always 1 or more. */

int main(int argc, char **argv) {
    int count = (argc - 1) / 2;
    if (count == 0) {
        printf("usage: ./a1_hosts NAME PORTS ...\n");
        return 1;
    }
    /* FILLMEIN: Get memory for `count` hosts, and check that you got it. */
    struct Host *hosts = NULL;

    for (int i = 0; i < count; i++) {
        hosts[i] = make_host(argv[1 + 2 * i], atoi(argv[2 + 2 * i]));
        printf("%s: %d\n", hosts[i].name, hosts[i].open_ports);
    }
    printf("total: %d\n", total_ports(hosts, count));
    printf("most open: %s\n", most_open(hosts, count)->name);

    /* FILLMEIN: give the memory back. */
    return 0;
}
