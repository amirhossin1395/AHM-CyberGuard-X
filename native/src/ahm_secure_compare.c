/* Copyright © 2026 AmirHosseinHajiMoradkhani
 * AHM CyberGuard X™ — defensive utility implementation.
 */
#include "ahm_secure_compare.h"

int ahm_constant_time_equal(
    const unsigned char* left,
    const unsigned char* right,
    size_t length
) {
    unsigned char difference = 0u;
    size_t index;

    if (length == 0u) {
        return 1;
    }
    if (left == NULL || right == NULL) {
        return 0;
    }

    for (index = 0u; index < length; ++index) {
        difference = (unsigned char)(difference | (unsigned char)(left[index] ^ right[index]));
    }
    return difference == 0u ? 1 : 0;
}
