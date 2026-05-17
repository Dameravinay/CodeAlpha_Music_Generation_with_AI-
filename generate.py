from music21 import stream, note
import random
notes = ['C4', 'E4', 'G4', 'A4', 'F4']
generated_notes = []
for i in range(50):
    prediction = random.choice(notes)
    generated_notes.append(prediction)
offset = 0
output_notes = []
for pattern in generated_notes:
    new_note = note.Note(pattern)
    new_note.offset = offset
    output_notes.append(new_note)
    offset += 0.5
midi_stream = stream.Stream(output_notes)
midi_stream.write('midi', fp='generated_music/output.mid')
print("Music Generated Successfully")