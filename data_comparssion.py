def run_length_encode(s):
    encoded = []
    prev_char = s[0]
    count = 1

    for char in s[1:]:
        if char == prev_char:
            count += 1
        else:
            encoded.append((prev_char, count))
            prev_char = char
            count = 1

    encoded.append((prev_char, count))
    return encoded
input_user=input()
a=run_length_encode(input_user)
print(a)

