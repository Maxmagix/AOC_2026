# Part 1
def letter_combinations(letters, length):
    if length == 0:
        return ['']
    if length == 1:
        return letters
    combinations = []
    for letter in letters:
        for combination in letter_combinations(letters, length - 1):
            combinations.append(letter + combination)
    return combinations


def does_match(barcode, combination):
    while len(combination) < len(barcode):
        combination += combination
    for i in range(len(barcode)):
        if (barcode[i] != '?' and barcode[i] != combination[i]):
            return False
    return True


def find_inner_pattern(barcode):
    known_letters = []
    known_letters = list(set(barcode))
    if '?' in known_letters:
        known_letters.remove('?')
    if len(known_letters) < 2:
        return 1
    for length in range(len(known_letters), len(barcode) + 1):
        combinations = letter_combinations(known_letters, length)
        for combination in combinations:
            if does_match(barcode, combination):
                print(combination)
                return length


lines = ''
with open('./puzzle_input.txt', 'r') as file:
    lines = file.read().splitlines()


def calculate_separately(lines):
    total = 0
    for nb, line in enumerate(lines):
        print('#' + str(nb + 1) + ": ", end=None)
        cost = find_inner_pattern(line)
        print(cost)
        total += cost
    print("total:", total)


calculate_separately(lines)


# Part 2

def combine_patterns(search, pattern):
    final_str = ''
    for i in range(max(len(search), len(pattern))):
        if i >= len(search):
            final_str += pattern[i]
        elif i >= len(pattern):
            final_str += search[i]
        else:
            if search[i] == '?' and pattern[i] == '?':
                final_str += '?'
            if search[i] != '?' and pattern[i] != '?' and search[i] != pattern[i]:
                return None
            if search[i] != '?' and (pattern[i] == '?' or search[i] == pattern[i]):
                final_str += search[i]
            elif pattern[i] != '?' and (search[i] == '?' or search[i] == pattern[i]):
                final_str += pattern[i]
    return final_str


def loop_patterns(patterns):
    final_str = patterns[0]
    for j in range(1, len(patterns)):
        if match := combine_patterns(final_str, patterns[j]):
            final_str = match
        else:
            final_str = None
            break
    return final_str


def pattern_search(barcode):
    known_letters = list(set(barcode))
    if '?' in known_letters:
        known_letters.remove('?')
    for length in range(len(known_letters), len(barcode) + 1):
        split_code = [barcode[i:i+length] for i in range(0, len(barcode), length)]
        if match := loop_patterns(split_code):
            print('combined: ', len(match), ' (', match, ')')
            return match
    print('error')


# pattern_search('rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r')
pattern_search(''.join(lines))
