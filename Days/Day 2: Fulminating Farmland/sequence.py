
seq = 'roygbv'


def instruction_len(instructions):
    total_diff = 0
    current_index = 0
    diff = 0
    for instruction in list(instructions):
        found = False
        while not found:
            next_index = current_index + 1
            current_index = 0 if next_index >= len(seq) else next_index
            diff += 1
            if instruction == seq[current_index]:
                total_diff += diff
                diff = 0
                found = True
    print(instructions, ':', total_diff)


def longest_sequence(instructions):
    inverted_seq = 'rvbgyo'
    final_seq = ''
    for index in range(len(inverted_seq)):
        for instruction in list(instructions):
            if instruction == inverted_seq[index]:
                final_seq += instruction
    instruction_len(final_seq)


lines = ''
with open('./input.txt', 'r') as file:
    lines = file.read()
# Part 1
instruction_len('obbvb')
instruction_len('roygbv')
instruction_len('vbgyor')
instruction_len('vvvvvv')
instruction_len(lines)
# Part 2
longest_sequence('vrvbvg')
longest_sequence('groovyyoyo')
longest_sequence('roygbvroygbvroygbv')
longest_sequence(lines)
