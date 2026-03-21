import re

def scan_for_vulnerabilities(files):
    patterns = {
        "eval_usage": r"eval\s*\(",
        "exec_usage": r"exec\s*\(",
        "input_usage": r"input\s*\(",
        "os_system": r"os\.system\s*\(",
    }

    findings = []

    for file in files:
        content = file["content"]
        lines = content.split("\n")

        for i, line in enumerate(lines):
            for vuln, pattern in patterns.items():
                if re.search(pattern, line):
                    findings.append({
                        "type": vuln,
                        "file": file["path"],
                        "line": i + 1,
                        "code": line.strip()
                    })

    return findings