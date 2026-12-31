rooms = {'A': 'Dirty', 'B': 'Dirty'}
pos = 'A'
while 'Dirty' in rooms.values():
    print("Vacuum at", pos)
    rooms[pos] = 'Clean'
    pos = 'B' if pos == 'A' else 'A'
print("All rooms are clean")
