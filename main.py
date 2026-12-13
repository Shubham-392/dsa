from recursion.recursion import (
    RatInAMaze,
    combination_sumIII,
    count_generate_parantheses,
    floodFillRecursive,
    generate_parantheses,
    generate_possible_Str,
    inplace_reverse,
    letter_combination_pn,
    letterCasePermutations,
    natural_factorial,
    natural_fibonacci,
    natural_sum,
    permutations,
    print_1_to_n,
    print_linear_n,
    print_n_times,
    restoreIPAddresses,
    visitGridRecursive,
)
from sorting.selection_sort import selection_sort


def sorting_manual_test():
    arr = [1, 4, 65, 23, 56, 23, 75, 13, 0]
    selection_sort(arr)

    print(arr)


def main():
    print("Hello from dsa!")
    print_n_times("SHUBHAM", 10, end=" | ")
    print("\n")
    print_linear_n(10, end=" | ")
    print("\n")
    print_1_to_n(1, 10, end=" | ")
    print("\n")
    natural_sum(10)
    print("\n")
    natural_factorial(10)
    print("\n")
    print(inplace_reverse([1, 2, 3, 4, 5]))
    print("\n")
    natural_fibonacci(10)


def visitMatrix(arr, row, col, visited: list[list[bool]]):
    print(f"({row}, {col}) ", end="  ")
    if (
        (row < 0)
        or (row >= len(arr))
        or (col < 0)
        or (col >= len(arr))
        or visited[row][col]
    ):
        return

    print(arr[row][col], end="  |  ")
    print(visited)
    visited[row][col] = True
    # visit each cell up, down, left, right
    # for going up we have to subtract row-1
    # for down we have to add the row+1
    # for left we have to minus from column as col-1
    #  of right we have to plus in column as col+1
    visitMatrix(arr, row - 1, col, visited)  # up
    visitMatrix(arr, row + 1, col, visited)  # down
    visitMatrix(arr, row, col - 1, visited)  # left
    visitMatrix(arr, row, col + 1, visited)  # right


if __name__ == "__main__":
    # main()
    # sorting_manual_test()
    # print(consecutive_sum_I(0, [2, 3, 6, 7], [], 7))  # reuse the same element any times
    # print(consecutive_sum_II(0, [1, 1, 2], [], 3))  # use the element atmost once
    # print(subset_sum_I(0, [3, 1, 2], []))
    # generate_parantheses(4, 0, 0, "")
    # print(count_generate_parantheses(4, 0, 0, ""))
    # letter_combination_pn("792", 0, "")
    # combination_sumIII(3, 9, 1, [])
    # restoreIPAddresses("25525511135", 0, [])
    # permutations([1,1,3], [], [False]*3)

    # visitMatrix([['A', 'B', 'C', 'D'],['E', 'F', 'G', 'H'],['I', 'J', 'K', 'L'],['M', 'N', 'O', 'P']],0,0, [[False for _ in range(4)] for _ in range(4)])
    #
    print(
        visitGridRecursive(
            [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]],
            0,
            0,
            0,
            [
                [False, False, False, False],
                [False, False, False, False],
                [False, False, False, False],
            ],
            "ABCB",
        )
    )

    RatInAMaze([[1,1],[0,1]], 0,0, [[False, False], [False, False]], "")
    arr = [[1,1],[0,1]]
    print(floodFillRecursive(arr, 0, 0, 80, arr[0][0]))
    letterCasePermutations("a1b2", "", 0)
    generate_possible_Str(3, "")