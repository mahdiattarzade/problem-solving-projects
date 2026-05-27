def justify_text(words, max_width):
    lines = []
    current_line = []
    current_length = 0

    for word in words:
        if current_length + len(word) + len(current_line) > max_width:
            for i in range(max_width - current_length):
                current_line[i % (len(current_line)-1 or 1  )] +=' '
            lines.append(''.join(current_line))
      
            current_line, current_length = [], 0
        current_line.append(word)
        current_length += len(word)

    lines.append(' '.join(current_line).ljust(max_width))
    print(lines)
    for i in lines:
        print(i)


words = ["This", "is", "a", "text", "justification", "problem", "for", "testing", "list", "manipulation."]
max_width = 16
result = justify_text(words, max_width)
for line in result:
    print(f"{line}")
