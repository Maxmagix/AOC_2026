def find_common(number_of_items, most_common=True):
    items_occurences = {}
    with open('./puzzle_input.txt', 'r') as file:
        lines = file.read().splitlines()
        items_occurences = {
            int(item_id): lines.count(item_id) for item_id in set(lines)
        }
    sorted_items = sorted(items_occurences.items(), key=lambda x: x[1], reverse=most_common)
    sorted_items = dict(sorted_items[:number_of_items])
    print(sorted_items)
    result = 1
    [result := result * item_id for item_id in sorted_items.keys()]
    print(result)


find_common(3, most_common=True)
find_common(3, most_common=False)
