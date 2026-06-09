import os
import re

filepath = 'backend/models.py'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Make sure it's at the top
if 'from django.utils.timezone import now' not in content[:300]:
    content = content.replace('from django.db import models', 'from django.db import models\nfrom django.utils.timezone import now')

# Clean up any local imports we might have added by mistake inside classes
content = content.replace('    from django.utils.timezone import now\n', '')

# Replace auto_now_add=True with default=now globally if any exist
content = content.replace('auto_now_add=True', 'default=now')

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
