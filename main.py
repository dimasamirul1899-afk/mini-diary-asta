from pathlib import Path

ENTRY = (
    "My boss asked me to anonymize the staff survey, then identify who wrote "
    "'I fear retaliation'; I was faster at the second task."
)

output = Path('/output')
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.txt').write_text(ENTRY, encoding='utf-8')
