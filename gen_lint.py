import os

OUTDIR = "lint_warnings"
os.makedirs(OUTDIR, exist_ok=True)

FILES = {
    "sim_scheduler.cpp.lint": """\
sim_scheduler.cpp:42:12: warning: variable 'timeout_cycles' is used uninitialized [-Wuninitialized]
    if (timeout_cycles > MAX_CYCLES) return false;
sim_scheduler.cpp:38:9: note: 'timeout_cycles' declared here
    int timeout_cycles;
""",
    "event_queue.cpp.lint": """\
event_queue.cpp:87:1: warning: control reaches end of non-void function [-Wreturn-type]
event_queue.cpp:65:5: note: in function 'int EventQueue::pop()'
""",
    "vsp_pass.cpp.lint": """\
vsp_pass.cpp:203:9: warning: unused variable 'alias_count' [-Wunused-variable]
    int alias_count = 0;
vsp_pass.cpp:231:9: warning: unused variable 'debug_mode' [-Wunused-variable]
    bool debug_mode = false;
""",
    "memory_pool.cpp.lint": """\
memory_pool.cpp:17:8: warning: variable 'MemPool_Size' does not follow naming convention [readability-identifier-naming]
memory_pool.cpp:55:6: warning: function 'AllocateBlock' does not follow naming convention [readability-identifier-naming]
""",
    "netlist_parser.cpp.lint": """\
netlist_parser.cpp:301:121: warning: line exceeds 120 characters [whitespace/line_length]
netlist_parser.cpp:418:1: warning: consider breaking this function into smaller units [function/length]
""",
}

for fname, content in FILES.items():
    path = os.path.join(OUTDIR, fname)
    with open(path, "w") as f:
        f.write(content)
    print(f"wrote {path}")

print(f"\n{len(FILES)} lint files generated in {OUTDIR}/")
