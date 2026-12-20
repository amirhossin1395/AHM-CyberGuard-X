/* Copyright © 2026 AmirHosseinHajiMoradkhani
 * AHM CyberGuard X™ — defensive utility interface.
 */
#ifndef AHM_SECURE_COMPARE_H
#define AHM_SECURE_COMPARE_H

#include <stddef.h>

#if defined(_WIN32)
  #if defined(AHM_NATIVE_EXPORTS)
    #define AHM_C_EXPORT __declspec(dllexport)
  #else
    #define AHM_C_EXPORT __declspec(dllimport)
  #endif
#else
  #define AHM_C_EXPORT __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif

/* Returns 1 when all bytes match, 0 otherwise. Length must be equal for both inputs. */
AHM_C_EXPORT int ahm_constant_time_equal(
    const unsigned char* left,
    const unsigned char* right,
    size_t length
);

#ifdef __cplusplus
}
#endif

#endif
