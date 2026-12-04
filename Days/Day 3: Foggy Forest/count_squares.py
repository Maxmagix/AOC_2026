def count_squares(lines):
    lines = [list(line) for line in lines]
    square_count = 0
    max_y = len(lines)
    max_x = len(lines[0])
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char in ('#', '*'):
                offset_max_x = max_x - x
                offset_max_y = max_y - y
                for offset_x in range(offset_max_x):
                    for offset_y in range(offset_max_y):
                        if (
                            # not same pos
                            (offset_x > 0) and
                            # limits
                            (
                                x - offset_y >= 0 and
                                y + offset_x < max_y and
                                x - offset_y + offset_x < max_x and
                                y + offset_y + offset_x < max_y
                            ) and
                            # match
                            lines[y + offset_y][x + offset_x] in ('#', '*') and
                            lines[y + offset_x][x - offset_y] in ('#', '*') and
                            lines[y + offset_y + offset_x][x - offset_y + offset_x] in ('#', '*')
                        ):
                            square_count += 1
                            lines[y][x] = '*'
                            lines[y + offset_y][x + offset_x] = '*'
                            lines[y + offset_x][x - offset_y] = '*'
                            lines[y + offset_y + offset_x][x - offset_y + offset_x] = '*'
                            
    print('\n'.join([''.join(line) for line in lines]))
    print(square_count)


lines = ''
with open('./input.txt', 'r') as file:
    lines = file.read().splitlines()

count_squares(lines)
