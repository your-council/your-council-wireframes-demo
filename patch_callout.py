import io, sys
edits = {
    'index.html': [('<h2>Not sure where to start?</h2>', '<h2>If you need help to find a service</h2>')],
    'roads-and-highways.html': [('<h2>Not sure where to start?</h2>', '<h2>If you need help to find a service</h2>')],
    'report-a-pothole.html': [("<h2>Can't find what you need?</h2>", '<h2>If you cannot find what you need</h2>')],
}
for path, pairs in edits.items():
    s = io.open(path, encoding='utf-8').read()
    for old, new in pairs:
        if old not in s:
            sys.exit('missing in ' + path + ': ' + old)
        s = s.replace(old, new, 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
print('patched ok')
