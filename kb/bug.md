# BUG — Lint warnings indicating potential runtime misbehavior

Code compiles but may crash, corrupt memory, or produce wrong results.
Must be fixed before committing.

Common patterns:
- Uninitialized variable: read before write → undefined behavior
  (look for: -Wuninitialized, "is used uninitialized")
- Missing return value: non-void function exits without returning
  (look for: -Wreturn-type, "control reaches end of non-void function")
- Implicit function declaration: function called without prototype
  (look for: -Wimplicit-function-declaration, "implicit declaration")
- NULL pointer dereference: pointer used after null check
  (look for: -Wnull-dereference, "may be dereferenced after null check")
- Out-of-bounds access: array index past end of array
  (look for: -Warray-bounds, "past the end of the array")
- Signed/unsigned mismatch: negative int compared to size_t wraps to huge positive
  (look for: -Wsign-compare, "comparison of different signedness")
- Use-after-free: memory accessed after being freed
  (look for: -Wuse-after-free, "use of memory after it is freed")

Severity:
  critical — memory safety issues (NULL deref, OOB, use-after-free)
  medium   — wrong behavior but not necessarily a crash (uninitialized, missing return)
