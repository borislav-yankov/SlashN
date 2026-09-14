class Error:
    def __init__(self, type, message, hint = None):
        self.type = type
        self.message = message
        if hint is not None:
            self.hint = "Hint: " + hint
        else:
            self.hint = ""

def ERROR(error, line):
    exit(f"[SlashN] {error.type} Error caught at line {line}: {error.message}\n{error.hint}")