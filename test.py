import re

with open('index.html', encoding='utf-8') as f:
    content = f.read()

print('Accueil count:', content.count('Accueil'))
print('a tag count:', content.count('href="index.html"'))
print('button count:', content.count('<button'))
