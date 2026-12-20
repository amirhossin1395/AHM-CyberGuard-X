// Copyright © 2026 AmirHosseinHajiMoradkhani
// AHM CyberGuard X™ native engine. Legal and defensive use only.
#include <cstddef>
#include <cstdint>
#include <thread>
#include "ahm_secure_compare.h"

#if defined(_WIN32)
  #define AHM_EXPORT extern "C" __declspec(dllexport)
#else
  #define AHM_EXPORT extern "C" __attribute__((visibility("default")))
#endif

AHM_EXPORT const char* ahm_native_engine_version() {
    return "1.0.0";
}

AHM_EXPORT const char* ahm_native_os_name() {
#if defined(_WIN32)
    return "Windows";
#elif defined(__APPLE__)
    return "macOS";
#elif defined(__linux__)
    return "Linux";
#else
    return "Unknown";
#endif
}

AHM_EXPORT const char* ahm_native_architecture() {
#if defined(_M_X64) || defined(__x86_64__)
    return "x86_64";
#elif defined(_M_ARM64) || defined(__aarch64__)
    return "ARM64";
#elif defined(_M_IX86) || defined(__i386__)
    return "x86";
#else
    return "unknown";
#endif
}

AHM_EXPORT std::uint32_t ahm_native_logical_cpu_count() {
    const unsigned int count = std::thread::hardware_concurrency();
    return count == 0 ? 1u : count;
}

AHM_EXPORT std::uint32_t ahm_native_pointer_bits() {
    return static_cast<std::uint32_t>(sizeof(void*) * 8u);
}

AHM_EXPORT int ahm_native_constant_time_equal(
    const unsigned char* left,
    const unsigned char* right,
    std::size_t length
) {
    return ahm_constant_time_equal(left, right, length);
}
