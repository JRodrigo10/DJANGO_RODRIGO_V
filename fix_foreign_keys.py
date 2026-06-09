import os
import re

filepath = 'backend/models.py'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Add null=True, blank=True to ForeignKeys missing it
content = re.sub(r'(ForeignKey\([^)]+on_delete=models\.CASCADE\))', r'\1', content)
# Wait, replacing with \1 does nothing. Let's do it properly:
lines = content.split('\n')
new_lines = []
for line in lines:
    if 'models.ForeignKey(' in line and 'null=True' not in line:
        line = line.replace('on_delete=models.CASCADE', 'null=True, blank=True, on_delete=models.CASCADE')
    new_lines.append(line)

content = '\n'.join(new_lines)

# Also fix the previous issue where regex missed the date fields. Wait, date fields are fine.
# Let's fix missing CharFields uniqueness missing null=True
content = content.replace("ruc = models.CharField(max_length=20, unique=True)", "ruc = models.CharField(max_length=20, unique=True, null=True, blank=True)")
content = content.replace("nombre = models.CharField(max_length=100, unique=True)", "nombre = models.CharField(max_length=100, unique=True, null=True, blank=True)")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
