def permutations_with_logs(nums):
    result = []

    def backtrack(path, remaining, depth):
        indent = "  " * depth   # 深さに応じてインデント生成

        print(f"{indent}path={path}, remaining={remaining}")

        if not remaining:
            print(f"{indent}→ 完成！ {path}")
            result.append(path.copy())
            return

        for i in range(len(remaining)):
            x = remaining[i]
            print(f"{indent}選ぶ: {x}")

            # choose
            path.append(x)

            # 次の remaining
            print(f"remaining[:{i}]：{remaining[:i]}")
            print(f"remaining[{i} + 1:]：{remaining[i + 1:]}")
            next_remaining = remaining[:i] + remaining[i + 1:]

            # 再帰
            backtrack(path, next_remaining, depth + 1)

            # unchoose（pop）
            print(f"{indent}戻る(pop): {path[-1]} を削除")
            path.pop()

    backtrack([], nums, 0)
    return result


permutations_with_logs([1, 2, 3])


#################################
### 補足 ###
# 初期状態
#  path = []
#  remaining = [1,2,3]
#                                                    []
#                      ┌───────────────────────────────┬───────────────────────────────┐
#             choose 1                                choose 2                        choose 3
#                      1                                2                                3  ← x
#                   [1]                              [2]                              [3] ← path
#             remaining=[2,3]                    remaining=[1,3]                 remaining=[1,2]

#       ┌─────────────┬─────────────┐    ┌─────────────┬─────────────┐    ┌─────────────┬─────────────┐
#  choose 2           choose 3       choose 1           choose 3       choose 1           choose 2
#       2                3               1                3                  1                2 ← x
#     [1,2]            [1,3]           [2,1]            [2,3]              [3,1]            [3,2] ← path
#  remaining=[3]    remaining=[2]   remaining=[3]    remaining=[1]     remaining=[2]    remaining=[1]

#       │                │              │                │                 │                │
#  choose 3           choose 2       choose 3        choose 1           choose 2        choose 1
#       3                2              3                1                 2                1
#    [1,2,3]         [1,3,2]         [2,1,3]         [2,3,1]            [3,1,2]         [3,2,1] ← 完成！
#  remaining=[]     remaining=[]     remaining=[]    remaining=[]       remaining=[]     remaining=[]
