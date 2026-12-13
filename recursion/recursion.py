# recursion in python


from typing import Any


def print_n_times(name: str, n: int = 5, end="\n"):
    if n == 0:
        return
    print(name, end=end)
    print_n_times(name, n - 1, end)


def print_1_to_n(i: int, n: int, end="\n"):
    if i > n:
        return
    print(i, end=end)
    print_1_to_n(i + 1, n, end)


def print_linear_n(n: int, end="\n"):  # from N to 1
    if n == 0:
        return
    print(n, end=end)
    print_linear_n(n - 1, end)


# functional recursion problems example
def sum_n_natural(n: int):
    if n == 0:
        return 0
    return n + sum_n_natural(n - 1)


def natural_sum(i: int):  # i is the target interger where to stoop the sum like 1 to i
    print(f"Sum of {i} Natural numbers is : {sum_n_natural(n=i)}")


def factorial_n(n: int):
    if n == 0:
        return 1
    return n * (factorial_n(n - 1))


def natural_factorial(i: int):
    print(f"Factorail of {i} Natural numbers is : {factorial_n(n=i)}")


# reverse an array using recursion
# user is responsible for passing the right as length of array
def reverse_arr(arr: list[int], left: int, right: int):
    if left > right:
        return

    (arr[left], arr[right]) = (arr[right], arr[left])
    reverse_arr(arr, left + 1, right - 1)


def inplace_reverse(arr: list[int]):
    reverse_arr(arr, left=0, right=len(arr) - 1)
    return arr


# checkk if the given string is palindrome or not using recursion
def palindrome_recurse(s: str, left: int, right: int):
    # similar to reversse the array with left and right
    if s[left] != s[right]:
        return False
    if left > right:
        return True
    return palindrome_recurse(s, left + 1, right - 1)


# ######################## Multiple Recursion Calls ####################################


def fibonacci(n: int):
    # return the nth fibonacci number
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def natural_fibonacci(n: int):
    print(f"The fibonacci number at {n}: {fibonacci(n)}")


################ Recursion further application in dynamic programming ########################
#
#
# claude: it is the first step of dp problems in dsa and following are the topics where recursion is used
# DSA topics that use recursion
# % Backtracking: subsets, permutations, N-Queens, Sudoku
# % Trees (binary tree, BST): traversals, height, LCA, path sum
# % Divide and conquer: merge sort, quick sort, binary search
# % Dynamic programming: recursion + memoization is the starting point of every DP problem
# % Graphs: DFS, cycle detection, connected components
# % Linked lists: reverse, merge, palindrome check
# % Strings and arrays: generate parentheses, combinations, subsequences
#
# me: let's give it a try and learn the recursion as i think dp is hard af.
#
# case: subsequences
def subsequence(start: int, s: list[int] | str, current: list[int]):
    """
    subsequence:
        A subsequence is a group of elements taken from the array in `the same order`,
        where you may skip any of them.
        For [3, 1, 2], the group [3, 2] is a subsequence, but [2, 3] is not, because the order changed.

    NOTE: in this you cannot take the same element twice
    return: all subsquences can be made from the list of ints
    """
    # base case: when we reach the end of array stop it
    if start == len(s):
        print(current)

        return

    current.append(s[start])
    subsequence(start + 1, s, current)
    # undo the pick
    current.pop()

    subsequence(start + 1, s, current)


def subsequence_target_sum(
    start: int, s: list[int] | str, current: list[int], target: int
):
    """
    subsequence:
        A subsequence is a group of elements taken from the array in `the same order`,
        where you may skip any of them.
        For [3, 1, 2], the group [3, 2] is a subsequence, but [2, 3] is not, because the order changed.

    return: total number of subsquences can be made from the list of ints which have sum equal to `target`
    """
    # base case: when we reach the end of array stop it
    if start == len(s):
        if sum(current) == target:
            return 1

        return 0

    current.append(s[start])
    left = subsequence(start + 1, s, current, target)
    # undo the pick
    current.pop()

    right = subsequence(start + 1, s, current, target)

    return left + right


def consecutive_sum_I(start: int, s: list[int], current: list[int], target: int):
    """
    `Consecutive Sum I (reuse the same element)`

    after you pick an element, you are allowed to pick the same element again. So
    in the take branch, you do not move to the next index. You stay on the same one.

    returns: all number of subsquences can be made from the list of ints which have sum equal to `target` even though
             we can can reuse the same element any number of times

    """

    # base case: when target remaining is less than or equal to zero than stop the recursion and return 1 otherwiise return 0
    if target < 0:
        return 0
    elif target == 0:
        return 1

    elif start == len(s) and target != 0:
        return 0

    # current:list[int] is required when i have to print the subsequence
    current.append(s[start])
    # stay on the same index and target we will be reduced as we have included the element in our subsequence
    left = consecutive_sum_I(start, s, current, target - s[start])
    # clear the append
    current.pop()

    right = consecutive_sum_I(start + 1, s, current, target)

    return left + right


def consecutive_sum_II(start: int, s: list[int], current: list[int], target: int):
    """
    `Consecutive Sum II (unique combinations)`

    after you pick an element, you are not allowed to pick the same element again.

    Array s can conatin duplicates and the result should be count of unique combinations

    returns: all number of subsquences can be made from the list of ints which have sum equal to `target` even though use each element atmost once

    """

    # base case: when target remaining is less than or equal to zero than stop the recursion and return 1 otherwiise return 0
    if target < 0:
        return 0
    elif target == 0:
        return 1

    elif start == len(s) and target != 0:
        return 0

    # current:list[int] is required when i have to print the subsequence
    current.append(s[start])
    # stay on the same index and target we will be reduced as we have included the element in our subsequence
    left = consecutive_sum_II(start + 1, s, current, target - s[start])
    # clear the append
    current.pop()
    # not take: jump over all copies of the current value
    drop_start = start + 1
    while drop_start < len(s) and s[drop_start] == s[start]:
        drop_start += 1

    right = consecutive_sum_II(drop_start, s, current, target)

    return left + right


def subset_sum_I(start: int, s: list[int], current: list[int]):
    result = []

    def subsequences(start: int, s: list[int] | str, current: list[int]):
        # base case: when we reach the end of array stop it
        if start == len(s):
            subset_sum = sum(current)

            result.append(subset_sum)
            return

        current.append(s[start])
        subsequences(start + 1, s, current)
        # undo the pick
        current.pop()

        subsequences(start + 1, s, current)

    subsequences(0, s, [])
    return result


################################### PERMUTATIONS ######################################################


def permutations(arr: list[int], current: list[int], hash_arr: list[bool]):
    """
    No reptition is allowed in here
    """
    if len(current) == len(arr):
        print(current)
        return

    for i in range(len(arr)):
        if i > 0 and arr[i] == arr[i - 1] and not hash_arr[i - 1]:
            continue
        if not hash_arr[i]:
            current.append(arr[i])
            hash_arr[i] = True
            permutations(arr, current, hash_arr)
            current.pop()
            hash_arr[i] = False


# generate parantheses
# Given n pairs of parentheses, generate all strings of length 2n that
# are well-formed (every opening bracket has a matching closing bracket in the right order).
# Example 1: n = 1 → "()"
# Example 2: n = 2 → "(())", "()()"
#
#


def generate_parantheses(n: int, open_count: int, close_count: int, current: str):
    """
    Given n pairs of parentheses, generate all strings of length 2n that
    are well-formed (every opening bracket has a matching closing bracket in the right order).
    """
    if len(current) == 2 * n:
        print(current)
        return

    if open_count < n:
        generate_parantheses(n, open_count + 1, close_count, current + "(")

    if open_count > close_count:
        generate_parantheses(n, open_count, close_count + 1, current + ")")


def count_generate_parantheses(n: int, open_count: int, close_count: int, current: str):
    """
    Given n pairs of parentheses, generate all strings of length 2n that
    are well-formed (every opening bracket has a matching closing bracket in the right order).
    """
    if len(current) == 2 * n:
        return 1

    left = 0
    right = 0
    if open_count < n:
        left = count_generate_parantheses(n, open_count + 1, close_count, current + "(")

    if open_count > close_count:
        right = count_generate_parantheses(
            n, open_count, close_count + 1, current + ")"
        )

    return left + right


def palindrome_partitioning(s: str, start: int, result: list[str]):
    if start == len(s):
        print(result)
        return

    for end in range(start, len(s)):
        piece = s[start : end + 1]
        if palindrome_recurse(piece, 0, len(s) - 1):
            result.append(piece)
            palindrome_partitioning(s, end + 1, result)
            result.pop()


hash_table = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}


def letter_combination_pn(digit: str, start: int, current_str: str):
    if not digit:
        print([])
        return

    if start == len(digit):
        print(current_str)
        return

    for letter in hash_table[digit[start]]:
        # append the letter

        letter_combination_pn(digit, start + 1, current_str + letter)


def combination_sumIII(k: int, target: int, start: int, current_arr: list[int]):
    if len(current_arr) == k:
        if sum(current_arr) == target:
            print(current_arr)
            return
        return

    for i in range(start, 10):
        current_arr.append(i)
        combination_sumIII(k, target, i + 1, current_arr)
        current_arr.pop()


def valid_part(part: str):
    if (int(part) > 255) or (int(part) < 0):
        return False
    if len(part) > 1:
        return not part.startswith("0")

    return True


def restoreIPAddresses(s: str, start: int, parts: list[str]):

    if len(parts) == 4:
        if start == len(s):
            print(".".join(parts))
            return
        return

    for length in range(1, 4):
        if (start + length) > len(s):
            break
        part = s[start : start + length]
        if valid_part(part):
            parts.append(part)
            restoreIPAddresses(s, start + length, parts)
            parts.pop()


# lettercasepermutations
def letterCasePermutations(s:str, current:str, idx:int):
    if idx ==len(s):
        print(current)
        return

    if s[idx].isdigit():
        # add to the current and jump to next index
        letterCasePermutations(s, current+s[idx], idx+1)

    else:
        # lowercase
        letterCasePermutations(s, current+(s[idx].lower()), idx+1)
        # uppercase
        letterCasePermutations(s, current+(s[idx].upper()), idx+1)
    

# generate binary strings without adjancent zeroes
def generate_possible_Str(n, current:str):
    if len(current) == n:
        print(current)
        return

    if current.endswith("0"):
        generate_possible_Str(n, current+"1")
    else:   
        # add zero
        generate_possible_Str(n, current+"0")
        generate_possible_Str(n, current+"1")


# let's work in grid with loops and also recursion
def visitGridLoop(arr: list[list[Any]]):
    for row in len(arr):
        for col in len(arr[row]):
            print(arr[row][col])


def visitGridRecursive(
    arr: list[list[Any]],
    index: int,
    row: int,
    col: int,
    visited: list[list[bool]],
    word: str,
):

    if index == len(word):
        return True

    if (
        (row < 0)
        or (row >= len(arr))
        or (col < 0)
        or (col >= len(arr[0]))
        or visited[row][col]
    ):
        return False

    if word[index] != arr[row][col]:
        return False

    print(arr[row][col], end="  |  ")

    visited[row][col] = True
    # visit each cell up, down, left, right
    # for going up we have to subtract row-1
    # for down we have to add the row+1
    # for left we have to minus from column as col-1
    #  of right we have to plus in column as col+1
    found1 = visitGridRecursive(arr, index + 1, row - 1, col, visited, word)  # up
    found2 = visitGridRecursive(arr, index + 1, row + 1, col, visited, word)  # down
    found3 = visitGridRecursive(arr, index + 1, row, col - 1, visited, word)  # left
    found4 = visitGridRecursive(arr, index + 1, row, col + 1, visited, word)  # right
    found = found1 or found2 or found3 or found4
    visited[row][col] = False

    return found


def RatInAMaze(
    arr: list[list[Any]], row: int, col: int, visited: list[list[bool]], path: str
):

    if (
        (row < 0)
        or (row >= len(arr))
        or (col < 0)
        or (col >= len(arr[0]))
        or visited[row][col]
    ) or (arr[row][col] == 0):
        return

    if row == len(arr) - 1 and (col == len(arr[0]) - 1):
        print(path)
        return

    visited[row][col] = True
    # visit each cell up, down, left, right
    # for going up we have to subtract row-1
    # for down we have to add the row+1
    # for left we have to minus from column as col-1
    #  of right we have to plus in column as col+1
    RatInAMaze(arr, row - 1, col, visited, path + "U")  # up
    RatInAMaze(arr, row + 1, col, visited, path + "D")  # down
    RatInAMaze(arr, row, col - 1, visited, path + "L")  # left
    RatInAMaze(arr, row, col + 1, visited, path + "R")  # right

    visited[row][col] = False


def floodFillRecursive(
    image: list[list[int]], sr: int, sc: int, color: int, old_color: int
):
    if ((sr < 0) or (sr >= len(image)) or (sc < 0) or (sc >= len(image[0]))) or (
        image[sr][sc] != old_color
    ):
        return image

    if image[sr][sc] != color:
        # color with new color
        image[sr][sc] = color

    floodFillRecursive(image, sr - 1, sc, color, old_color)  # up
    floodFillRecursive(image, sr + 1, sc, color, old_color)  # down
    floodFillRecursive(image, sr, sc - 1, color, old_color)  # left
    floodFillRecursive(image, sr, sc + 1, color, old_color)  # right

    return image


def floodfillwrapper(image, sr, sc, color):
    old_color = image[sr][sc]
    if old_color == color:
        return image

    return floodFillRecursive(image, sr, sc, color, old_color)


# hard pruning problems
# what is pruning?
# -- Pruning means stopping a branch early,
#    when you can already see it will never give a valid answer.
# in above problems: generate parantheses is good example for pruning problem
# nqueen have solution upto n<=27
def nqueens(
    n: int,
    row: int,
    cols: set[int],
    down_right: set[int],
    down_left: set[int],
    placed: list[int],
    result: list[list[int]],
):
    if row == n:  # every row has a queen
        result.append(placed[:])
        return

    for col in range(n):
        if col in cols or (row - col) in down_right or (row + col) in down_left:
            continue  # attacked cell, skip (pruning)

        cols.add(col)  # place the queen
        down_right.add(row - col)
        down_left.add(row + col)
        placed.append(col)

        nqueens(n, row + 1, cols, down_right, down_left, placed, result)

        placed.pop()  # undo
        cols.remove(col)
        down_right.remove(row - col)
        down_left.remove(row + col)
