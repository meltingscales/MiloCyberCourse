/* 3f: structs, which came before objects.
 *
 * A struct groups related variables into one type. It's what classes grew out of:
 * a class is roughly a struct + functions that operate on it.
 *
 * main() is written for you, but it won't compile until you write the pieces it uses.
 * Expected output:
 *     Student #1: grade=93.5 class=CS101
 *     Student #2: grade=78.0 class=CS101
 *     Student #3: grade=88.2 class=CYBER200
 *     Average: 86.57
 *     sizeof(struct Student) = 40
 *     Student #1: grade=100.0 class=CS101
 *
 *     gcc -Wall -std=c11 student.c -o student && ./student
 */
#include <stdio.h>
#include <string.h>

/* FILLMEIN: define struct Student with exactly these fields, in this order:
 *     int id;  float grade;  char class_name[32];
 */

/* FILLMEIN: struct Student make_student(int id, float grade, const char *class_name)
 * Fill in and return a struct. Copy class_name SAFELY: it must never overflow class_name[32]
 * and must always end in '\0' (snprintf(dst, sizeof dst, "%s", src) is one easy way).
 */

/* FILLMEIN: void print_student(const struct Student *s)
 * Prints exactly:  Student #<id>: grade=<grade with 1 decimal> class=<class_name>
 * Note: s is a POINTER, so fields are accessed with s->id (same as (*s).id).
 */

/* FILLMEIN: float average_grade(const struct Student *students, int count) */

int main(void) {
    struct Student roster[3];
    roster[0] = make_student(1, 93.5f, "CS101");
    roster[1] = make_student(2, 78.0f, "CS101");
    roster[2] = make_student(3, 88.2f, "CYBER200");

    for (int i = 0; i < 3; i++) {
        print_student(&roster[i]);
    }
    printf("Average: %.2f\n", average_grade(roster, 3));
    printf("sizeof(struct Student) = %zu\n", sizeof(struct Student));

    struct Student *best = &roster[0];  /* a pointer to roster[0], not a copy */
    best->grade = 100.0f;               /* so this changes roster[0] itself */
    print_student(&roster[0]);
    return 0;
}
