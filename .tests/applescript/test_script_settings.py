"""Include the standalone AppleScript checks in unittest discovery."""
import add_cue
import global_options
import workspace_binding


def load_tests(loader, tests, pattern):
    for module in (workspace_binding, add_cue, global_options):
        tests.addTests(loader.loadTestsFromModule(module))
    return tests
