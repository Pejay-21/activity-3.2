def find_largest(numbers):
    largest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
            return largest


def remove_duplicates(items):
    unique_items = []
    for item in items:
        if item not in unique_items:
            unique_items.append(item)
            return unique_items


def get_first_n_items(items, amount):
    return items[:amount]


def count_occurrences(items, target):
    count = 0
    for item in items:
        if item == target:
            count += 1
            return count


def reverse_list(items):
    return items[::-1]


if __name__ == "__main__":
    print("find_largest =", find_largest([3, 9, 2]))
    print("remove_duplicates =", remove_duplicates([1, 2, 2, 3, 1]))
    print("get_first_n_items =", get_first_n_items([1, 2, 3, 4, 5], 3))
    print("count_occurrences =", count_occurrences([1, 2, 2, 3], 2))
    print("reverse_list =", reverse_list([1, 2, 3]))