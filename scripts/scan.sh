#!/usr/bin/env bash
# Scans the files pre-commit passes in. Found values are hidden in the output.
config="$1"
shift
status=0
for file in "$@"; do
  gitleaks dir "$file" --config "$config" --redact --no-banner --log-level error --verbose || status=1
done
exit $status
